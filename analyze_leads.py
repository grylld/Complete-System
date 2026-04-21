import openpyxl
import math

wb = openpyxl.load_workbook('Leads_with_emails.xlsx')
ws = wb.active

rows = []
for row in ws.iter_rows(min_row=2, values_only=True):
    company = row[1]
    rating = row[2]
    reviews_raw = row[3]
    website = row[8]
    
    # Parse review count - remove parentheses and commas
    if reviews_raw:
        count_str = str(reviews_raw).replace('(', '').replace(')', '').replace(',', '').strip()
        try:
            count = int(count_str)
        except:
            count = 0
    else:
        count = 0
    
    rows.append({
        'company': company,
        'rating': float(rating) if rating else 0,
        'reviews': count,
        'website': website
    })

# Score = rating * log(reviews+1)
for r in rows:
    r['score'] = r['rating'] * math.log(r['reviews'] + 1) if r['reviews'] > 0 else 0

rows_sorted = sorted(rows, key=lambda x: x['score'], reverse=True)

print('TOP 10 by composite score (rating x log(reviews)):')
print('-' * 80)
for i, r in enumerate(rows_sorted[:10], 1):
    name = r['company']
    rating = r['rating']
    reviews = r['reviews']
    score = r['score']
    website = r['website']
    print(str(i) + '. ' + str(name))
    print('   Rating: ' + str(rating) + ' | Reviews: ' + str(reviews) + ' | Score: ' + str(round(score, 2)))
    print('   Website: ' + str(website))
    print()

print()
print('BOTTOM 5 by composite score (must have website):')
print('-' * 80)
rows_with_website = [r for r in rows_sorted if r['website']]
for i, r in enumerate(rows_with_website[-5:], 1):
    name = r['company']
    rating = r['rating']
    reviews = r['reviews']
    score = r['score']
    website = r['website']
    print(str(i) + '. ' + str(name))
    print('   Rating: ' + str(rating) + ' | Reviews: ' + str(reviews) + ' | Score: ' + str(round(score, 2)))
    print('   Website: ' + str(website))
    print()
