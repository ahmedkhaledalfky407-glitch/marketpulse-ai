import pandas as pd
import numpy as np
import os
import logging
from pathlib import Path
from typing import Dict, List, Any, Tuple

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataAnalyzer:
    """Core data analysis utilities for Phase 02"""
    
    def __init__(self, data_dir: str):
        self.data_dir = Path(data_dir)
        self.datasets = {}
        
    def load_all_datasets(self) -> Dict[str, pd.DataFrame]:
        """Load all datasets from the raw directory"""
        datasets = {}
        
        # Load all CSV files
        for csv_file in self.data_dir.glob("*.csv"):
            try:
                dataset_name = csv_file.stem
                df = pd.read_csv(csv_file)
                datasets[dataset_name] = df
                logger.info(f"Loaded {dataset_name}: {df.shape[0]} rows, {df.shape[1]} columns")
            except Exception as e:
                logger.error(f"Failed to load {csv_file}: {e}")
                
        self.datasets = datasets
        return datasets
    
    def analyze_dataset_metadata(self, df: pd.DataFrame, name: str) -> Dict[str, Any]:
        """Analyze dataset metadata for inventory"""
        return {
            "name": name,
            "rows": df.shape[0],
            "columns": df.shape[1],
            "column_names": list(df.columns),
            "dtypes": df.dtypes.astype(str).to_dict(),
            "missing_values": df.isnull().sum().to_dict(),
            "memory_usage_mb": df.memory_usage(deep=True).sum() / (1024**2),
            "unique_values": {col: df[col].nunique() for col in df.columns},
            "sample_data": df.head(3).to_dict('records')
        }

class QualityChecker:
    """Data quality assessment utilities"""
    
    def __init__(self):
        self.quality_metrics = {}
        
    def assess_completeness(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Assess data completeness"""
        total_cells = df.size
        missing_cells = df.isnull().sum().sum()
        completeness_pct = (total_cells - missing_cells) / total_cells * 100
        
        return {
            "completeness_percentage": completeness_pct,
            "total_cells": total_cells,
            "missing_cells": missing_cells,
            "critical_columns": self._check_critical_columns(df)
        }
    
    def assess_uniqueness(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Assess data uniqueness for key columns"""
        uniqueness_results = {}
        
        # Check primary key columns if they exist
        potential_keys = []
        for col in df.columns:
            if 'id' in col.lower() or col.endswith('_id'):
                potential_keys.append(col)
                
        for key_col in potential_keys[:3]:  # Check first 3 potential keys
            if key_col in df.columns:
                unique_count = df[key_col].nunique()
                total_count = len(df)
                uniqueness_pct = unique_count / total_count * 100
                
                uniqueness_results[key_col] = {
                    "unique_count": unique_count,
                    "total_count": total_count,
                    "uniqueness_percentage": uniqueness_pct,
                    "has_duplicates": unique_count < total_count
                }
                
        return uniqueness_results
    
    def assess_consistency(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Assess data consistency"""
        issues = []
        
        # Check for mixed data types
        for col in df.columns:
            if df[col].dtype == 'object':
                # Check for numeric values in object columns
                try:
                    numeric_conversion = pd.to_numeric(df[col], errors='coerce')
                    numeric_percent = numeric_conversion.notna().sum() / len(df) * 100
                    if numeric_percent > 0:
                        issues.append({
                            "column": col,
                            "issue": "Mixed data types (numeric values in object column)",
                            "affected_percentage": numeric_percent
                        })
                except:
                    pass
        
        return {"issues": issues}
    
    def _check_critical_columns(self, df: pd.DataFrame) -> List[str]:
        """Check for missing critical business columns"""
        critical_columns_by_dataset = {
            "olist_customers_dataset": ["customer_id", "city", "state"],
            "olist_orders_dataset": ["order_id", "customer_id", "order_status"],
            "olist_order_items_dataset": ["order_id", "product_id", "price"],
            "olist_products_dataset": ["product_id", "category_name"],
            "olist_sellers_dataset": ["seller_id", "seller_name"],
            "olist_order_reviews_dataset": ["review_id", "order_id"],
            "olist_order_payments_dataset": ["payment_id", "order_id", "value"],
            "olist_geolocation_dataset": ["geolocation_zip_code"]
        }
        
        dataset_name = None
        for name in df.columns:
            if name in ["olist_customers_dataset", "olist_orders_dataset", 
                       "olist_order_items_dataset", "olist_products_dataset",
                       "olist_sellers_dataset", "olist_order_reviews_dataset",
                       "olist_order_payments_dataset", "olist_geolocation_dataset"]:
                dataset_name = name
                break
                
        if dataset_name and dataset_name in critical_columns_by_dataset:
            missing_critical = []
            for critical_col in critical_columns_by_dataset[dataset_name]:
                if critical_col not in df.columns:
                    missing_critical.append(critical_col)
            return missing_critical
        
        return []

class BusinessAligner:
    """Business alignment assessment for 38 business questions"""
    
    def __init__(self):
        self.business_questions_by_domain = {
            "Sales Performance": {
                "questions": 5,
                "required_datasets": ["olist_orders_dataset", "olist_order_items_dataset", "olist_order_payments_dataset"],
                "question_examples": [
                    "Total revenue generated by Olist",
                    "Sales performance trends over time",
                    "Product categories with most revenue"
                ]
            },
            "Customer Behavior": {
                "questions": 5,
                "required_datasets": ["olist_customers_dataset", "olist_orders_dataset"],
                "question_examples": [
                    "Customer segmentation",
                    "Purchase patterns",
                    "Customer lifetime value"
                ]
            },
            "Seller Performance": {
                "questions": 3,
                "required_datasets": ["olist_sellers_dataset", "olist_order_items_dataset"],
                "question_examples": [
                    "Top-performing sellers",
                    "Seller ratings analysis",
                    "Seller geographic distribution"
                ]
            },
            "Product Performance": {
                "questions": 5,
                "required_datasets": ["olist_products_dataset", "olist_order_items_dataset"],
                "question_examples": [
                    "Category performance",
                    "Product pricing analysis",
                    "Product popularity trends"
                ]
            },
            "Revenue Analysis": {
                "questions": 3,
                "required_datasets": ["olist_order_payments_dataset", "olist_orders_dataset", "olist_order_items_dataset"],
                "question_examples": [
                    "Revenue by category",
                    "Revenue by region",
                    "Payment method analysis"
                ]
            },
            "Delivery Performance": {
                "questions": 5,
                "required_datasets": ["olist_orders_dataset", "olist_customers_dataset", "olist_geolocation_dataset"],
                "question_examples": [
                    "Delivery time analysis",
                    "On-time delivery rates",
                    "Delivery cost analysis"
                ]
            },
            "Customer Satisfaction": {
                "questions": 5,
                "required_datasets": ["olist_order_reviews_dataset", "olist_orders_dataset"],
                "question_examples": [
                    "Customer satisfaction ratings",
                    "Review sentiment analysis",
                    "Product reputation"
                ]
            },
            "Geographic Performance": {
                "questions": 4,
                "required_datasets": ["olist_customers_dataset", "olist_orders_dataset", "olist_geolocation_dataset"],
                "question_examples": [
                    "Regions with highest sales",
                    "Geographic distribution",
                    "City performance analysis"
                ]
            }
        }
        
    def assess_alignment(self, available_datasets: List[str]) -> Dict[str, Any]:
        """Assess alignment with 38 business questions"""
        
        alignment_results = {}
        total_questions_supported = 0
        
        for domain, info in self.business_questions_by_domain.items():
            # Check dataset coverage
            required = info["required_datasets"]
            available = available_datasets
            
            covered_datasets = 0
            for req_dataset in required:
                # Find matching dataset name
                matching_datasets = [d for d in available if req_dataset in d or d in req_dataset]
                if matching_datasets:
                    covered_datasets += 1
            
            coverage_percentage = (covered_datasets / len(required)) * 100 if required else 0
            
            is_fully_supported = coverage_percentage == 100
            
            alignment_results[domain] = {
                "domain": domain,
                "questions_count": info["questions"],
                "required_datasets": required,
                "available_datasets": available,
                "dataset_coverage_percentage": coverage_percentage,
                "fully_supported": is_fully_supported,
                "missing_datasets": [d for d in required if d not in available]
            }
            
            if is_fully_supported:
                total_questions_supported += info["questions"]
        
        return {
            "alignment_results": alignment_results,
            "total_questions_supported": total_questions_supported,
            "total_business_questions": 38,
            "overall_alignment_percentage": (total_questions_supported / 38) * 100
        }

class ReportGenerator:
    """Generate Phase 02 documentation reports"""
    
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def generate_dataset_inventory_report(self, inventory_data: Dict[str, Any], 
                                        output_path: str = "dataset_inventory.md"):
        """Generate comprehensive dataset inventory report"""
        
        report = f"# Dataset Inventory Report\n\n"
        report += f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        for dataset_name, metadata in inventory_data.items():
            report += f"## {dataset_name}\n\n"
            report += f"- **Rows**: {metadata['rows']:,}\n"
            report += f"- **Columns**: {metadata['columns']}\n"
            report += f"- **Memory Usage**: {metadata['memory_usage_mb']:.2f} MB\n"
            report += f"- **Column Names**: {', '.join(metadata['column_names'])}\n"
            report += f"- **Data Types**: {metadata['dtypes']}\n"
            report += f"- **Missing Values**: {metadata['missing_values']}\n"
            report += f"- **Unique Values per Column**: {metadata['unique_values']}\n\n"
            report += f"**Sample Data (first 3 rows)**:\n\n"
            report += f"```json\n{metadata['sample_data']}\n```\n\n"
            report += "---\n\n"
            
        # Save to file
        full_path = self.output_dir / output_path
        with open(full_path, 'w') as f:
            f.write(report)
            
        logger.info(f"Dataset inventory report saved to {full_path}")
        return full_path
    
    def generate_data_quality_report(self, quality_data: Dict[str, Any], 
                                    output_path: str = "data_quality.md"):
        """Generate comprehensive data quality assessment report"""
        
        report = f"# Data Quality Assessment Report\n\n"
        report += f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        # Overall quality assessment
        overall = quality_data.get("overall_assessment", {})
        report += f"## Overall Quality Assessment\n\n"
        report += f"- **Completeness**: {overall.get('completeness', 'N/A')}%\n"
        report += f"- **Uniqueness**: {overall.get('uniqueness', 'N/A')}%\n"
        report += f"- **Consistency**: {overall.get('consistency', 'N/A')}%\n"
        report += f"- **Validity**: {overall.get('validity', 'N/A')}%\n"
        report += f"- **Integrity**: {overall.get('integrity', 'N/A')}%\n\n"
        
        # Detailed dataset quality
        report += f"## Dataset-Specific Quality Analysis\n\n"
        
        for dataset_name, quality in quality_data.get("datasets", {}).items():
            report += f"### {dataset_name}\n\n"
            report += f"**Completeness Assessment**:\n"
            completeness = quality.get("completeness", {})
            report += f"- Completeness: {completeness.get('completeness_percentage', 'N/A')}%\n"
            report += f"- Total Cells: {completeness.get('total_cells', 'N/A'):,}\n"
            report += f"- Missing Cells: {completeness.get('missing_cells', 'N/A'):,}\n"
            
            critical_missing = completeness.get("critical_columns", [])
            if critical_missing:
                report += f"- **Missing Critical Columns**: {', '.join(critical_missing)}\n"
            
            report += f"\n**Uniqueness Assessment**:\n"
            uniqueness = quality.get("uniqueness", {})
            for key_col, metrics in uniqueness.items():
                report += f"- **{key_col}**: {metrics.get('uniqueness_percentage', 'N/A')}% unique (has duplicates: {metrics.get('has_duplicates', False)})\n"
            
            report += f"\n**Consistency Assessment**:\n"
            consistency = quality.get("consistency", {})
            for issue in consistency.get("issues", []):
                report += f"- **{issue['column']}**: {issue['issue']} ({issue.get('affected_percentage', 0):.1f}% affected)\n"
            
            report += "\n"
            
        # Save to file
        full_path = self.output_dir / output_path
        with open(full_path, 'w') as f:
            f.write(report)
            
        logger.info(f"Data quality report saved to {full_path}")
        return full_path
    
    def generate_alignment_report(self, alignment_data: Dict[str, Any], 
                                 output_path: str = "alignment_assessment.md"):
        """Generate business alignment assessment report"""
        
        report = f"# Business Alignment Assessment Report\n\n"
        report += f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        overall = alignment_data.get("overall_alignment", {})
        report += f"## Overall Business Alignment\n\n"
        report += f"- **Business Questions Supported**: {overall.get('total_questions_supported', 0)} out of 38\n"
        report += f"- **Overall Alignment**: {overall.get('overall_alignment_percentage', 0):.1f}%\n\n"
        
        report += f"## Domain-Specific Alignment Analysis\n\n"
        
        for domain, results in alignment_data.get("domain_results", {}).items():
            report += f"### {domain}\n\n"
            report += f"- **Questions in Domain**: {results.get('questions_count', 0)}\n"
            report += f"- **Dataset Coverage**: {results.get('dataset_coverage_percentage', 0):.1f}%\n"
            report += f"- **Fully Supported**: {'✅ Yes' if results.get('fully_supported', False) else '❌ No'}\n"
            
            if results.get('missing_datasets'):
                report += f"- **Missing Datasets**: {', '.join(results['missing_datasets'])}\n"
            
            report += "\n"
            
        # Save to file
        full_path = self.output_dir / output_path
        with open(full_path, 'w') as f:
            f.write(report)
            
        logger.info(f"Alignment report saved to {full_path}")
        return full_path
    
    def generate_analysis_plan(self, analysis_plan: Dict[str, Any], 
                               output_path: str = "analysis_plan.md"):
        """Generate Phase 03 analysis planning document"""
        
        report = f"# Phase 03 Analysis Planning Document\n\n"
        report += f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        report += f"## Data Preparation Requirements\n\n"
        prep = analysis_plan.get("data_preparation", {})
        report += f"### Immediate Actions Required:\n"
        for action in prep.get("immediate_actions", []):
            report += f"- {action}\n"
            
        report += f"\n### Quality Improvement Plans:\n"
        for improvement in prep.get("quality_improvements", []):
            report += f"- {improvement}\n"
            
        report += f"\n## Analysis Scope Confirmation\n\n"
        scope = analysis_plan.get("analysis_scope", {})
        report += f"- **Business Questions to Address**: {scope.get('business_questions_count', 'N/A')} out of 38\n"
        report += f"- **Key Analyses Required**: {len(scope.get('required_analyses', []))}\n"
        for analysis in scope.get("required_analyses", []):
            report += f"  - {analysis}\n"
            
        report += f"\n## Risk Assessment\n\n"
        risk = analysis_plan.get("risk_assessment", {})
        report += f"### Identified Risks:\n"
        for risk_item in risk.get("high_priority_risks", []):
            report += f"- **{risk_item.get('risk', 'N/A')}**: {risk_item.get('impact', 'N/A')} impact - {risk_item.get('mitigation', 'N/A')}\n"
            
        report += f"\n## Resource Requirements\n\n"
        resources = analysis_plan.get("resource_requirements", {})
        report += f"- **Storage Required**: {resources.get('storage_required', 'N/A')} GB\n"
        report += f"- **Processing Power**: {resources.get('processing_power', 'N/A')}\n"
        report += f"- **Team Training**: {resources.get('team_training', 'N/A')}\n"
            
        # Save to file
        full_path = self.output_dir / output_path
        with open(full_path, 'w') as f:
            f.write(report)
            
        logger.info(f"Analysis plan saved to {full_path}")
        return full_path