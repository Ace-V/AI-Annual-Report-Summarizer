# AI-Annual-Report-Summarizer
# 📄 Annual Report Summarizer

A Streamlit-based web application that extracts, processes, and summarizes key sections from annual report PDFs using Hugging Face's AI models.

## 🚀 Features

- **PDF Text Extraction**: Automatically extracts text from uploaded PDF files
- **Smart Section Filtering**: Identifies and filters content by predefined business categories
- **AI-Powered Summarization**: Uses Hugging Face models to generate concise summaries
- **Interactive Web Interface**: Easy-to-use Streamlit interface with real-time processing
- **Customizable Sections**: Choose which sections to prioritize for summarization

## 📋 Supported Sections

The application can identify and summarize the following key sections from annual reports:

- **Financial Statements**: Balance sheets, income statements, cash flow, revenue, expenses
- **Risk Factors**: Business risks, uncertainties, exposures, vulnerabilities
- **Management Discussion**: MD&A, strategic insights, performance reviews
- **Business Overview**: Company profile, business model, operations
- **Future Outlook**: Forecasts, expectations, strategic direction

## 🛠️ Prerequisites

- Python 3.7 or higher
- Hugging Face account and API key
- Access to a Hugging Face summarization model

## 📦 Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd annual-report-summarizer
```

2. Install required dependencies:
```bash
pip install streamlit PyPDF2 requests
```

3. Run the application:
```bash
streamlit run "Summarizer-1st try.py"
```

## 🔧 Setup

### 1. Get Hugging Face API Key

1. Create an account at [Hugging Face](https://huggingface.co/)
2. Go to your profile settings → Access Tokens
3. Create a new token with read permissions

### 2. Choose a Summarization Model

Popular options include:
- `https://api-inference.huggingface.co/models/facebook/bart-large-cnn`
- `https://api-inference.huggingface.co/models/t5-base`
- `https://api-inference.huggingface.co/models/sshleifer/distilbart-cnn-12-6`

## 📱 Usage

1. **Launch the Application**: Run the Streamlit app and open it in your browser
2. **Upload PDF**: Select your annual report PDF file
3. **Enter Credentials**: 
   - Input your Hugging Face API key
   - Provide the model API URL
4. **Select Sections**: Choose which sections you want to summarize
5. **Process**: The app will extract text, filter by keywords, and generate summaries
6. **Review Results**: View organized summaries by section

## ⚙️ Configuration

### Chunking Parameters
- `MAX_CHUNK_LENGTH`: Maximum characters per text chunk (default: 800)
- Chunk limit per section: 10 chunks maximum

### Section Keywords
You can modify the `SECTION_KEYWORDS` dictionary to customize keyword matching:

```python
SECTION_KEYWORDS = {
    "Custom Section": ["keyword1", "keyword2", "keyword3"],
    # Add more sections as needed
}
```

## 🔍 How It Works

1. **PDF Processing**: PyPDF2 extracts text from all pages
2. **Text Chunking**: Large text is split into manageable chunks
3. **Keyword Filtering**: Chunks are filtered based on section-specific keywords
4. **AI Summarization**: Each relevant chunk is sent to Hugging Face for summarization
5. **Results Compilation**: Summaries are organized and displayed by section

## ⚠️ Limitations

- **API Rate Limits**: Hugging Face has rate limits for free accounts
- **PDF Quality**: OCR-scanned PDFs may have extraction issues
- **Processing Time**: Large documents may take several minutes to process
- **Model Dependencies**: Summary quality depends on the chosen Hugging Face model

## 🐛 Troubleshooting

### Common Issues

**"Error: 503 - Model Loading"**
- The Hugging Face model is starting up. Wait 30-60 seconds and try again.

**"No summary generated"**
- Check if your API key is correct
- Verify the model URL is accessible
- Ensure the PDF contains readable text

**"Empty chunks skipped"**
- Normal behavior for PDFs with formatting issues
- Try a different PDF or check file quality

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. Areas for improvement:

- Add support for more file formats (DOCX, TXT)
- Implement OCR for scanned PDFs
- Add more sophisticated section detection
- Include export functionality for summaries
- Add batch processing capabilities

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review Hugging Face API documentation
3. Open an issue in this repository

## 🙏 Acknowledgments

- **Streamlit**: For the web application framework
- **Hugging Face**: For providing AI summarization models
- **PyPDF2**: For PDF text extraction capabilities

---

Made with ❤️ for efficient annual report analysis
