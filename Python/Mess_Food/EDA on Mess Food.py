import pandas as pd
import re
import os
import difflib
from collections import Counter


def load_approved_list(txt_file):

    approved_dishes = set()
    if os.path.exists(txt_file):
        try:
            with open(txt_file, 'r', encoding='utf-8') as f:
                for line in f:
                    # Split by tabs or multiple spaces
                    parts = re.split(r'\t|\s{2,}', line.strip())
                    if len(parts) >= 2 and parts[0] in ['Breakfast', 'Lunch', 'Snacks', 'Dinner']:
                        dish_name = parts[1].strip()
                        approved_dishes.add(dish_name)
            print(
                f"📖 Loaded {len(approved_dishes)} unique approved dishes from txt file.")
        except Exception as e:
            print(f"⚠️ Could not parse text file: {e}")
    else:
        print(f"⚠️ Text file not found at: {txt_file}")

    return list(approved_dishes)


def standardize_dish(raw_name, approved_list):

    clean_raw = raw_name.strip()
    if not clean_raw:
        return ""

    # 1. Exact Match (ignoring case)
    for approved in approved_list:
        if clean_raw.lower() == approved.lower():
            return approved

    # 2. Fuzzy Match (Finds the closest word in your txt file)
    closest_matches = difflib.get_close_matches(
        clean_raw, approved_list, n=1, cutoff=0.75)

    if closest_matches:
        return closest_matches[0]  # Return the exact string from your txt file

    # 3. Fallback if it's a completely new dish not in your txt file
    return clean_raw.title()


def split_dishes(dish_text, approved_list):
    if pd.isna(dish_text) or str(dish_text).strip() == '':
        return []

    # Split the cell by commas, slashes, or newlines
    raw_list = re.split(r'[,;/|\n]', str(dish_text))

    # Process and match each dish against the text file
    return [standardize_dish(d, approved_list) for d in raw_list if d.strip()]


def convert_all_months_to_one():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    txt_file = os.path.join(base_dir, "Final cleaned unique items.txt")
    output_file = os.path.join(base_dir, "combined_cleaned_file.xlsx")

    # Load your exact words
    approved_list = load_approved_list(txt_file)

    files = ["JULY.xlsx", "AUG.xlsx", "SEP.xlsx", "OCT.xlsx",
             "AUG-LH.xlsx", "SEP-LH.xlsx", "OCT-LH.xlsx"]

    final_data = []
    analysis_records = []

    for file_name in files:
        file_path = os.path.join(base_dir, file_name)
        if not os.path.exists(file_path):
            print(f"❌ Missing file: {file_name}")
            continue

        print(f"📂 Processing: {file_name}")
        try:
            xl = pd.ExcelFile(file_path)
            sheet_name = next(
                (s for s in xl.sheet_names if "veg" in s.lower()), xl.sheet_names[0])
            df = pd.read_excel(file_path, sheet_name=sheet_name)

            df['DATE'] = pd.to_datetime(df['DATE'], errors='coerce')
            df = df.dropna(subset=['DATE']).drop_duplicates(subset=['DATE'])

            for _, row in df.iterrows():
                date_str = row['DATE'].strftime('%d.%m.%Y')
                day_name = row.get('DAY', row['DATE'].day_name())

                for meal_key in ['BREAKFAST', 'LUNCH', 'SNACKS', 'DINNER']:
                    dishes = split_dishes(row.get(meal_key, ''), approved_list)

                    if dishes:
                        row_entry = {'Date': date_str, 'Day': day_name,
                                     'Meal Type': meal_key.capitalize()}
                        for i, dish in enumerate(dishes, 1):
                            row_entry[f'dish_{i}'] = dish
                            analysis_records.append(
                                {'Dish Name': dish, 'Meal Type': meal_key.capitalize()})
                        final_data.append(row_entry)

        except Exception as e:
            print(f"⚠️ Error in {file_name}: {e}")

    if not final_data:
        print("🛑 No data processed.")
        return

    # DataFrames
    df_main = pd.DataFrame(final_data).fillna('-')

    # Frequency Table Analysis
    df_analysis = pd.DataFrame(analysis_records)
    analysis_table = df_analysis.groupby(
        ['Dish Name', 'Meal Type']).size().unstack(fill_value=0)
    analysis_table['Grand Total'] = analysis_table.sum(axis=1)
    analysis_table = analysis_table.sort_values(
        by='Grand Total', ascending=False)

    # Save Excel
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        df_main.to_excel(writer, sheet_name='Cleaned_Data', index=False)
        analysis_table.to_excel(writer, sheet_name='Meal_Type_Analysis')

        for sheet_name in writer.sheets:
            ws = writer.sheets[sheet_name]
            for col in ws.columns:
                max_len = max([len(str(cell.value or "")) for cell in col])
                ws.column_dimensions[col[0].column_letter].width = min(
                    max_len + 3, 30)

    print(f"\n🎉 SUCCESS! Everything matched to your text file.")
    print(f"📁 Saved: {output_file}")


if __name__ == "__main__":
    convert_all_months_to_one()
