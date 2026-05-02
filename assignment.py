import requests
import pandas as pd
import random
import time

def fetch_leads(num_results=35):
    """
    Fetches random user data from an API to simulate lead generation.
    """
    url = f"https://randomuser.me/api/?results={num_results}&inc=name,email,location,login&nat=us,gb,ca"
    response = requests.get(url)
    
    if response.status_code != 200:
        print("Error fetching data from API.")
        return []

    data = response.json()['results']
    leads = []
    
    for item in data:
        first_name = item['name']['first']
        last_name = item['name']['last']
        name = f"{first_name} {last_name}"
        email = item['email']
        
        # Simulate missing emails for 10% of the data to test cleaning logic
        if random.random() < 0.1:
            email = None 
            
        location = f"{item['location']['city']}, {item['location']['country']}"
        
        # Generate a LinkedIn URL based on the name
        linkedin = f"https://www.linkedin.com/in/{first_name.lower()}-{last_name.lower()}-{random.randint(100,999)}"
        
        leads.append({
            "Name": name,
            "Email": email,
            "LinkedIn": linkedin,
            "Location": location
        })
        
    return leads

def clean_and_process_leads(leads):
    """
    Cleans the lead data by removing duplicates, handling missing values,
    and ensuring consistent formatting. Includes a bonus scoring system.
    """
    # Convert to Pandas DataFrame
    df = pd.DataFrame(leads)
    
    # Intentionally duplicate a few rows to test duplicate removal
    df = pd.concat([df, df.sample(3)], ignore_index=True)
    
    # 1. Remove duplicates based on Name
    df.drop_duplicates(subset=['Name'], keep='first', inplace=True)
    
    # 2. Consistent formatting: Ensure Names are Title Case
    df['Name'] = df['Name'].str.title()
    
    # 3. Handle missing values: Generate emails for leads missing them (Bonus logic)
    # Using the format: firstname.lastname@company.com
    def generate_email(name):
        return name.lower().replace(' ', '.') + '@company.com'
    
    df['Email'] = df['Email'].fillna(df['Name'].apply(generate_email))
    
    # 4. Bonus Feature: Simple Filtering/Scoring System
    # Assign a lead score (1-10) based on location (e.g., higher score for 'United States')
    def calculate_score(location):
        score = random.randint(3, 7) # Base score
        if 'United States' in location:
            score += 3 # Priority market
        elif 'United Kingdom' in location:
            score += 2 # Secondary market
        return min(score, 10) # Max score of 10
        
    df['Lead Score'] = df['Location'].apply(calculate_score)
    
    # Sort by Lead Score in descending order
    df.sort_values(by='Lead Score', ascending=False, inplace=True)
    
    return df

def main():
    print("Fetching raw lead data...")
    raw_leads = fetch_leads(35)
    
    print(f"Collected {len(raw_leads)} raw leads.")
    
    print("Cleaning and processing data...")
    cleaned_df = clean_and_process_leads(raw_leads)
    
    print(f"Final cleaned leads: {len(cleaned_df)}")
    
    # Output to Excel
    output_filename = "cleaned_leads.xlsx"
    cleaned_df.to_excel(output_filename, index=False)
    print(f"Data successfully saved to {output_filename}")
    
    # Print sample
    print("\n--- Sample Output Preview ---")
    print(cleaned_df.head(5).to_string(index=False))

if __name__ == "__main__":
    main()
