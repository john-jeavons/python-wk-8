def load_data(file_path):
    import pandas as pd
    return pd.read_csv(file_path)

def preprocess_data(df):
    # Example preprocessing: fill missing values
    df['abstract'] = df['abstract'].fillna('No abstract available')
    df['authors'] = df['authors'].fillna('No authors available')
    return df

def get_top_journals(df, n=10):
    return df['journal'].value_counts().head(n)

def plot_publications_over_time(df):
    import matplotlib.pyplot as plt
    papers_per_year = df['year'].value_counts().sort_index()
    plt.figure(figsize=(8, 5))
    papers_per_year.plot(kind='bar')
    plt.xlabel('Year')
    plt.ylabel('Number of Publications')
    plt.title('Number of Publications Over Time')
    plt.tight_layout()
    plt.show()

def plot_distribution_by_source(df):
    import matplotlib.pyplot as plt
    plt.figure(figsize=(8, 5))
    df['source_x'].value_counts().plot(kind='bar')
    plt.xlabel('Source')
    plt.ylabel('Number of Papers')
    plt.title('Distribution of Paper Counts by Source')
    plt.tight_layout()
    plt.show()