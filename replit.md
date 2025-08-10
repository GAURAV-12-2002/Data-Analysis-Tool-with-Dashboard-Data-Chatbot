# Data Analytics Dashboard

## Overview

This is a comprehensive data analytics application built with Streamlit that provides an intuitive interface for data exploration, visualization, and AI-powered insights. The application features a multi-page architecture with dedicated sections for dashboard building, AI-powered data chat, and custom report generation. Users can upload CSV files and interact with their data through various analytical tools including drag-and-drop chart builders, natural language queries, and automated report generation.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit-based multi-page application with a modern, responsive design
- **Page Structure**: Main landing page (`app.py`) with three specialized pages accessible via navigation
  - Dashboard Builder: Interactive chart creation with drag-and-drop functionality
  - AI Chat: Natural language interface for data queries
  - Reports: Custom report generation and export capabilities
- **State Management**: Centralized session state management for data persistence across pages
- **UI Components**: Wide layout with expandable sidebar for configuration and context information

### Backend Architecture
- **Data Processing**: Pandas-based data handling with comprehensive preprocessing utilities
- **Chart Generation**: Plotly-powered visualization engine supporting multiple chart types (bar, line, pie, scatter, histogram, box plots)
- **AI Integration**: OpenAI GPT-4o integration for natural language data analysis and insights
- **Export System**: Multi-format export capabilities (CSV, Excel, HTML, PNG, SVG, JSON)

### Core Components
- **DataHandler**: Centralized data management with original data preservation and column analysis
- **ChartGenerator**: Plotly-based visualization factory with customizable chart configurations
- **AIAssistant**: Natural language processing interface with data context awareness
- **ExportUtils**: Comprehensive export functionality for dashboards, data, and visualizations

### Data Flow
- CSV file upload through Streamlit file uploader
- Data validation and preprocessing via DataHandler
- Session state storage for cross-page data availability
- Real-time chart generation and dashboard component management
- AI-powered analysis with contextual data understanding

## External Dependencies

### Core Framework
- **Streamlit**: Web application framework for the user interface
- **Pandas**: Data manipulation and analysis library
- **NumPy**: Numerical computing support

### Visualization
- **Plotly Express & Graph Objects**: Interactive charting and visualization
- **Plotly.io**: Chart export and rendering utilities

### AI Services
- **OpenAI API**: GPT-4o model integration for natural language data analysis
- Requires OPENAI_API_KEY environment variable configuration

### File Processing
- **openpyxl**: Excel file export functionality
- **io & base64**: File handling and encoding utilities

### Data Export
- JSON export for dashboard configurations
- Multi-format image export (PNG, SVG)
- HTML export for interactive charts
- Excel and CSV export for processed data