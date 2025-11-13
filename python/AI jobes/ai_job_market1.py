import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
# import seaborn as sns  <-- REMOVED

def format_indian_rupees(num):
    """
    Formats a number into the Indian numbering system (lakhs, crores)
    with commas and two decimal places.
    """
    if pd.isna(num):
        return num
    
    # Format to two decimal places
    s = f"{num:.2f}"
    
    parts = s.split('.')
    integer_part = parts[0]
    decimal_part = '.' + parts[1]

    # Apply Indian comma formatting
    if len(integer_part) <= 3:
        formatted_integer = integer_part
    else:
        last_three = integer_part[-3:]
        rest = integer_part[:-3]
        
        formatted_rest = ""
        while len(rest) > 2:
            formatted_rest = "," + rest[-2:] + formatted_rest
            rest = rest[:-2]
        formatted_rest = rest + formatted_rest
        
        formatted_integer = formatted_rest + "," + last_three

    return formatted_integer + decimal_part

try:
    AI_job_market_data = pd.read_csv(r"AI jobes\ai_job_market.csv")
    print("--- Original Columns ---")
    print(AI_job_market_data.columns)
    print("\n")
    
    # --- Salary Calculation ---
    salary = AI_job_market_data['salary_range_usd'].str.split('-', expand=True)
    min_salary = pd.to_numeric(salary[0].str.replace('$', '', regex=False).str.replace(',', '', regex=False))
    max_salary = pd.to_numeric(salary[1].str.replace('$', '', regex=False).str.replace(',', '', regex=False))
    average_salary = (min_salary + max_salary) / 2
    salary_ind = average_salary * 88 # Assuming 88 INR per USD
    AI_job_market_data.insert(3, "salary_ind", salary_ind) 
    
    # --- Date Time Conversion ---
    # This is needed for time-based analysis and charts
    if 'posted_date' in AI_job_market_data.columns:
        AI_job_market_data['posted_datetime'] = pd.to_datetime(AI_job_market_data['posted_date'], errors='coerce')
        AI_job_market_data = AI_job_market_data.dropna(subset=['posted_datetime'])
        AI_job_market_data['post_year'] = AI_job_market_data['posted_datetime'].dt.year
        AI_job_market_data['post_month_period'] = AI_job_market_data['posted_datetime'].dt.to_period('M')
    
    # --- Location Splitting ---
    # This is needed for location-based analysis
    regions = pd.Series(dtype=str) # Create empty series
    cities = pd.Series(dtype=str)
    if 'location' in AI_job_market_data.columns:
        location_parts = AI_job_market_data['location'].dropna().str.split(',', expand=True)
        if 0 in location_parts.columns:
            cities = location_parts[0].str.strip()
        if 1 in location_parts.columns:
            regions = location_parts[1].str.strip()

    # --- Step 6: Save Cleaned DataFrame ---
    # Saving after all data is processed and new columns are added
    AI_job_market_data.to_csv("ai_jobs_cleaned.csv", index=False)
    print("--- Cleaned DataFrame saved to 'ai_jobs_cleaned.csv' ---")
    print("\n")

    # --- Step 4: Aggregation / Analysis ---
    # (These variables will be used for printing and plotting)

    # 1. Job Title Aggregations
    job_title_counts = AI_job_market_data["job_title"].value_counts()
    avg_salary_per_job = AI_job_market_data.groupby("job_title")["salary_ind"].mean().sort_values(ascending=False)
    median_salary_per_job = AI_job_market_data.groupby("job_title")["salary_ind"].median().sort_values(ascending=False)
    
    # 2. Skill Aggregation
    common_skills = pd.Series(dtype=int)
    if 'skills_required' in AI_job_market_data.columns:
        skills_series = AI_job_market_data['skills_required'].dropna().str.split(',').explode().str.strip()
        common_skills = skills_series.value_counts()

    # 3. Company Aggregation
    company_counts = pd.Series(dtype=int)
    if 'company_name' in AI_job_market_data.columns:
        company_counts = AI_job_market_data['company_name'].value_counts()

    # 4. Location Aggregation
    location_counts = AI_job_market_data['location'].value_counts()
    region_counts = regions.value_counts()

    # 5. Time Trend Aggregation
    postings_per_month = pd.Series(dtype=int)
    avg_salary_by_year = pd.Series(dtype=float)
    if 'posted_date' in AI_job_market_data.columns:
        postings_per_month = AI_job_market_data.groupby('post_month_period').size()
        avg_salary_by_year = AI_job_market_data.groupby('post_year')['salary_ind'].mean()
        top_5_jobs = job_title_counts.head(5).index
        top_jobs_df = AI_job_market_data[AI_job_market_data['job_title'].isin(top_5_jobs)]
        top_jobs_trend = top_jobs_df.groupby(['post_year', 'job_title']).size().unstack(level='job_title', fill_value=0)

    # --- Print Analysis Results ---
    
    print("--- Top 10 Most Common Job Titles ---")
    print(job_title_counts.head(10))
    print("\n")
    
    print("--- Top 10 Avg Salary as per Job ---")
    print(avg_salary_per_job.head(10).apply(format_indian_rupees))
    print("\n")
    
    print("--- Top 10 Most Common Skills ---")
    print(common_skills.head(10))
    print("\n")

    print("--- Top 10 Most Common Companies ---")
    print(company_counts.head(10))
    print("\n")

    print("--- Top 10 Most Common Regions (States/Countries) ---")
    print(region_counts.head(10))
    print("\n")

    print("--- Job Postings per Month ---")
    print(postings_per_month.sort_index())
    print("\n")

    print("--- Average Salary (INR) by Year ---")
    print(avg_salary_by_year.sort_index().apply(format_indian_rupees))
    print("\n")

    # --- Step 5: Visualization ---
    
    print("--- Generating Visualizations... ---")
    
    # Set up a 2x2 grid for the plots
    fig, axes = plt.subplots(2, 2, figsize=(18, 14))
    # sns.set_style("whitegrid")  <-- REMOVED

    # --- 1. Bar Chart – Top 10 most in-demand job titles ---
    top_10_jobs = job_title_counts.head(10)
    # Replaced sns.barplot with plt.barh (horizontal bar chart)
    # Create a color map from viridis
    colors = plt.cm.viridis(np.linspace(0, 1, len(top_10_jobs)))
    axes[0, 0].barh(top_10_jobs.index, top_10_jobs.values, color=colors)
    axes[0, 0].set_title('Top 10 Most In-Demand Job Titles', fontsize=16)
    axes[0, 0].set_xlabel('Number of Postings', fontsize=12)
    axes[0, 0].set_ylabel('Job Title', fontsize=12)
    axes[0, 0].invert_yaxis() # Show the highest bar at the top
    axes[0, 0].grid(True, linestyle='--', alpha=0.6, axis='x')

    # --- 2. Pie Chart – Job share by country/location (Top 10 Regions) ---
    top_10_regions = region_counts.head(10)
    # Group remaining regions into 'Other'
    other_count = region_counts.iloc[10:].sum()
    pie_data = top_10_regions._append(pd.Series({'Other': other_count}))
    
    # Replaced sns.color_palette with a matplotlib colormap
    pie_colors = plt.cm.Set3(np.linspace(0, 1, len(pie_data)))
    
    axes[0, 1].pie(pie_data, labels=pie_data.index, autopct='%1.1f%%', startangle=140,
                   colors=pie_colors)
    axes[0, 1].set_title('Job Share by Region (Top 10 + Other)', fontsize=16)
    axes[0, 1].axis('equal') # Equal aspect ratio ensures that pie is drawn as a circle.

    # --- 3. Line Chart – Average salary trend over time ---
    if not avg_salary_by_year.empty:
        # Replaced sns.lineplot with plt.plot
        axes[1, 0].plot(avg_salary_by_year.index.astype(str), avg_salary_by_year.values, marker='o', color='royalblue', linewidth=2.5)
        axes[1, 0].set_title('Average Salary (INR) Trend by Year', fontsize=16)
        axes[1, 0].set_xlabel('Year', fontsize=12)
        axes[1, 0].set_ylabel('Average Salary (INR)', fontsize=12)
        # Format Y-axis to be more readable (this is a plt function)
        axes[1, 0].get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, p: format_indian_rupees(x)))
        axes[1, 0].grid(True, linestyle='--', alpha=0.6)
    else:
        axes[1, 0].text(0.5, 0.5, 'No date data available for salary trend', horizontalalignment='center', verticalalignment='center')
        axes[1, 0].set_title('Average Salary (INR) Trend by Year', fontsize=16)

    # --- 4. Histogram – Salary distribution ---
    # Replaced sns.histplot with plt.hist
    axes[1, 1].hist(AI_job_market_data['salary_ind'].dropna(), bins=30, color='darkorange', edgecolor='black')
    axes[1, 1].set_title('Salary (INR) Distribution', fontsize=16)
    axes[1, 1].set_xlabel('Salary (INR)', fontsize=12)
    axes[1, 1].set_ylabel('Frequency', fontsize=12)
    axes[1, 1].get_xaxis().set_major_formatter(plt.FuncFormatter(lambda x, p: format_indian_rupees(x)))
    axes[1, 1].grid(True, linestyle='--', alpha=0.6)
    
    # Adjust layout and save the figure
    plt.tight_layout(pad=3.0)
    
    # --- Step 6: Save Graphs ---
    plt.savefig('ai_job_trends.png')
    print("--- Charts saved to 'ai_job_trends.png' ---")
    
    # Display the plots
    plt.show()

except FileNotFoundError:
    print(f"Error: The file 'AI jobes\\ai_job_market.csv' was not found.")
    print("Please make sure the file path is correct.")
except Exception as e:
    print(f"An error occurred: {e}")