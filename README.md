# Data Analytics Dashboard

A comprehensive data analytics application built with Streamlit that provides an intuitive interface for data exploration, visualization, and AI-powered insights.

## Features

- **📊 Interactive Dashboard Builder**: Create custom dashboards with drag-and-drop chart components
- **🤖 AI-Powered Data Chat**: Ask questions about your data in natural language using OpenAI's GPT-4o
- **📈 Custom Report Generator**: Build and export detailed reports with multiple components
- **📁 CSV Data Upload**: Easy data upload with automatic validation and preprocessing
- **🎨 Multiple Chart Types**: Bar charts, line charts, pie charts, scatter plots, histograms, and box plots
- **📥 Export Capabilities**: Export dashboards, reports, and data in multiple formats (HTML, CSV, JSON, PNG, SVG)

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd data-analytics-dashboard
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file in the root directory and add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

4. Run the application:
```bash
streamlit run app.py --server.port 5000
```

## Usage

1. **Upload Data**: Use the sidebar to upload a CSV file
2. **Dashboard Builder**: Navigate to the Dashboard Builder page to create interactive charts
3. **AI Chat**: Use the AI Chat page to ask questions about your data in natural language
4. **Reports**: Generate custom reports with the Reports page

## Project Structure

```
├── app.py                      # Main application entry point
├── pages/
│   ├── 1_📊_Dashboard_Builder.py  # Interactive dashboard creation
│   ├── 2_🤖_AI_Chat.py           # AI-powered data chat interface
│   └── 3_📈_Reports.py           # Custom report generation
├── utils/
│   ├── data_handler.py         # Data processing and management
│   ├── chart_generator.py      # Chart creation utilities
│   ├── ai_assistant.py         # AI integration for data analysis
│   └── export_utils.py         # Export functionality
├── .streamlit/
│   └── config.toml             # Streamlit configuration
└── requirements.txt            # Python dependencies
```

## Dependencies

- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive data visualization
- **OpenAI**: AI-powered natural language processing
- **NumPy**: Numerical computing
- **openpyxl**: Excel file handling

## Configuration

The application uses the following configuration in `.streamlit/config.toml`:

```toml
[server]
headless = true
address = "0.0.0.0"
port = 5000
```

## Environment Variables

- `OPENAI_API_KEY`: Required for AI chat functionality

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Support

If you encounter any issues or have questions, please open an issue on GitHub.