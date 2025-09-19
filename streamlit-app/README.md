# Streamlit COVID-19 Research Papers Analysis App

This project is a Streamlit application designed to analyze and visualize metadata related to COVID-19 research papers. The app provides an interactive interface for users to explore the data, generate visualizations, and gain insights into publication trends and sources.

## Project Structure

```
streamlit-app
├── src
│   ├── app.py          # Main application file for the Streamlit app
│   └── utils.py        # Utility functions for data processing and visualization
├── data
│   └── sample-metadata.csv  # Sample dataset containing metadata of COVID-19 research papers
├── requirements.txt     # List of dependencies required to run the app
└── README.md            # Documentation for the project
```

## Features

- Interactive widgets such as sliders and dropdowns to filter and visualize data.
- Visualizations including bar charts and word clouds to represent publication trends and common terms in titles.
- Display of a sample of the dataset for user reference.

## Installation

To run the Streamlit app, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd streamlit-app
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```
   streamlit run src/app.py
   ```

## Usage

Once the app is running, you can interact with the widgets to filter the data and view various visualizations. The app will display a sample of the dataset, allowing you to understand the structure and content of the data being analyzed.

## Contributing

Contributions are welcome! If you have suggestions for improvements or new features, please open an issue or submit a pull request.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.