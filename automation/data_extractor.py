"""
Data extraction and combination for multi-part XLSX files
Handles ZIP extraction and XLSX combination
"""

import os
import zipfile
import json
from pathlib import Path
from typing import List, Optional, Dict, Any
import pandas as pd
import numpy as np
from datetime import datetime


class DataExtractor:
    """Handles XLSX extraction and combination"""

    def __init__(self, temp_dir: str = "/tmp/voc_data"):
        """Initialize extractor with temp directory"""
        self.temp_dir = temp_dir
        Path(self.temp_dir).mkdir(parents=True, exist_ok=True)

    def extract_zip(self, zip_path: str) -> Optional[List[str]]:
        """
        Extract ZIP file and return list of XLSX files sorted by part number

        Args:
            zip_path: Path to ZIP file

        Returns:
            List of paths to extracted XLSX files (sorted by part number) or None if failed
        """
        try:
            extract_dir = os.path.join(self.temp_dir, f"extract_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
            Path(extract_dir).mkdir(parents=True, exist_ok=True)

            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(extract_dir)

            # Find all XLSX files
            xlsx_files = []
            for root, dirs, files in os.walk(extract_dir):
                for file in files:
                    if file.endswith('.xlsx'):
                        xlsx_files.append(os.path.join(root, file))

            # Sort by part number (part_1, part_2, etc.)
            def get_part_num(path: str) -> int:
                match = __import__('re').search(r'part_(\d+)', path)
                return int(match.group(1)) if match else 999

            xlsx_files.sort(key=get_part_num)

            print(f"✅ Extracted {len(xlsx_files)} XLSX files from ZIP")
            for f in xlsx_files:
                print(f"   - {os.path.basename(f)}")

            return xlsx_files

        except Exception as e:
            print(f"❌ ZIP extraction failed: {e}")
            return None

    def combine_xlsx_parts(self, xlsx_paths: List[str]) -> Optional[pd.DataFrame]:
        """
        Combine multiple XLSX files into single DataFrame

        Args:
            xlsx_paths: List of paths to XLSX files

        Returns:
            Combined DataFrame or None if failed
        """
        try:
            dfs = []

            for xlsx_path in xlsx_paths:
                print(f"   Reading: {os.path.basename(xlsx_path)}...")
                df = pd.read_excel(xlsx_path, sheet_name=0)
                dfs.append(df)
                print(f"      - {len(df)} rows, {len(df.columns)} columns")

            # Concatenate all dataframes
            combined = pd.concat(dfs, ignore_index=True)
            print(f"\n✅ Combined {len(dfs)} XLSX files")
            print(f"   Total rows: {len(combined)}")
            print(f"   Columns: {list(combined.columns)}")

            return combined

        except Exception as e:
            print(f"❌ XLSX combination failed: {e}")
            return None

    def dataframe_to_analysis_string(self, df: pd.DataFrame) -> str:
        """
        Convert DataFrame to formatted string for Claude analysis

        Args:
            df: Combined call data DataFrame

        Returns:
            Formatted string suitable for VOC analysis
        """
        try:
            # Normalize column names (lowercase, no spaces)
            df.columns = df.columns.str.lower().str.replace(r'\s+', '_', regex=True)

            # Identify key columns (with fuzzy matching)
            def find_column(df, patterns: List[str]) -> Optional[str]:
                """Find column matching any of the patterns"""
                for col in df.columns:
                    for pattern in patterns:
                        if pattern.lower() in col.lower():
                            return col
                return None

            call_id_col = find_column(df, ['call_id', 'id', 'callid', 'resource_name'])
            transcript_col = find_column(df, ['transcript', 'call_transcript', 'text', 'content'])
            summary_col = find_column(df, ['summary', 'call_summary', 'notes', 'description'])
            recording_col = find_column(df, ['recording', 'audio', 'url', 'link', 'recording_url'])
            sentiment_col = find_column(df, ['sentiment', 'sentiment_score', 'emotion', 'mood'])
            duration_col = find_column(df, ['duration', 'call_duration', 'length', 'time'])
            date_col = find_column(df, ['date', 'call_date', 'timestamp', 'created_at', 'datetime'])
            category_col = find_column(df, ['category', 'call_category', 'issue_type', 'reason'])
            subcategory_col = find_column(df, ['sub_category', 'subcategory', 'sub-category', 'reason_detail'])

            # Build analysis string
            lines = [
                f"VOC DATA SUMMARY",
                f"================",
                f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                f"Total Calls: {len(df)}",
                f"Columns Available: {', '.join(df.columns)}",
                f"",
                f"CALL DATA:",
                f"---------",
            ]

            # Use stratified sampling: spread across all calls to maintain data distribution
            # (Groq has token limits ~12K TPM, so we sample 100 calls distributed across all 1840)
            total_calls = len(df)
            sample_size = 100
            if total_calls > sample_size:
                # Sample 100 calls evenly spaced across the entire dataset
                # This maintains representative distribution while staying within token limits
                indices = (total_calls * np.arange(sample_size) / sample_size).astype(int)
                sample_df = df.iloc[indices].reset_index(drop=True)
            else:
                sample_df = df

            for idx, row in sample_df.iterrows():
                call_num = idx + 1
                call_parts = []

                if category_col and pd.notna(row.get(category_col)):
                    call_parts.append(row[category_col])

                if subcategory_col and pd.notna(row.get(subcategory_col)):
                    call_parts.append(row[subcategory_col])

                if sentiment_col and pd.notna(row.get(sentiment_col)):
                    call_parts.append(f"({row[sentiment_col]})")

                # Compact format: Call N: Category > Sub-Category (Sentiment)
                call_line = f"Call {call_num}: {' > '.join(call_parts)}"
                lines.append(call_line)

            # Add summary statistics
            lines.extend([
                "",
                f"METADATA:",
                f"---------",
                f"Total Calls in Dataset: {len(df)}",
                f"Sample Size Used: {len(sample_df)} (evenly distributed)",
                f"Analysis represents all {len(df)} calls (stratified sampling)",
            ])

            return "\n".join(lines)

        except Exception as e:
            print(f"❌ Failed to format data: {e}")
            return ""

    def extract_recording_samples(self, df: pd.DataFrame, n: int = 5) -> List[Dict[str, Any]]:
        """
        Extract N sample calls with recording URLs for Slack highlights

        Args:
            df: Call data DataFrame
            n: Number of samples to extract

        Returns:
            List of call dicts with id, summary, and recording URL
        """
        try:
            # Normalize column names
            df.columns = df.columns.str.lower().str.replace(r'\s+', '_', regex=True)

            # Find columns
            def find_column(df, patterns: List[str]) -> Optional[str]:
                for col in df.columns:
                    for pattern in patterns:
                        if pattern.lower() in col.lower():
                            return col
                return None

            call_id_col = find_column(df, ['call_id', 'id', 'callid'])
            summary_col = find_column(df, ['summary', 'call_summary', 'notes', 'description'])
            recording_col = find_column(df, ['recording', 'audio', 'url', 'link', 'recording_url'])

            samples = []

            # Filter rows with recording URLs
            if recording_col:
                rows_with_recordings = df[df[recording_col].notna()].head(n)

                for idx, row in rows_with_recordings.iterrows():
                    sample = {
                        'call_id': row.get(call_id_col, f'call_{idx}') if call_id_col else f'call_{idx}',
                        'summary': str(row.get(summary_col, 'N/A'))[:100],
                        'recording_url': row[recording_col],
                    }
                    samples.append(sample)

            print(f"✅ Extracted {len(samples)} sample calls with recordings")
            return samples

        except Exception as e:
            print(f"⚠️  Could not extract recording samples: {e}")
            return []


def process_data(zip_path: str) -> Optional[tuple]:
    """
    Full pipeline: extract ZIP → combine XLSX → format for analysis

    Args:
        zip_path: Path to VOC report ZIP file

    Returns:
        Tuple of (analysis_string, recording_samples, total_calls) or None if failed
    """
    try:
        extractor = DataExtractor()

        # Extract ZIP
        xlsx_files = extractor.extract_zip(zip_path)
        if not xlsx_files:
            return None

        # Combine XLSX files
        print("\n📊 Combining XLSX files...")
        df = extractor.combine_xlsx_parts(xlsx_files)
        if df is None:
            return None

        # Format for analysis
        print("\n📝 Formatting for VOC analysis...")
        analysis_string = extractor.dataframe_to_analysis_string(df)

        # Extract recording samples
        recording_samples = extractor.extract_recording_samples(df, n=5)

        return (analysis_string, recording_samples, len(df))

    except Exception as e:
        print(f"❌ Data processing failed: {e}")
        return None


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        zip_path = sys.argv[1]
        result = process_data(zip_path)
        if result:
            analysis_str, samples, total = result
            print(f"\n✅ Processed {total} calls")
            print(f"Analysis string length: {len(analysis_str)} chars")
            print(f"Recording samples: {len(samples)}")
        else:
            print("❌ Processing failed")
