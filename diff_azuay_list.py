from bs4 import BeautifulSoup


def extract_species_counts(file_path):
    with open(file_path, encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')

    species_map = {}

        
    for li in soup.find_all('li', class_='BirdList-list-list-item'):
        time_tag = li.find('time')
        if time_tag and time_tag.has_attr('datetime'):
            is_exotic = li.find('svg', class_='Icon--exoticEscapee') is not None
            if is_exotic:
                continue
            observer_div = li.find('div', class_='Obs-observer')
            birder_tag = observer_div.select_one('span:not(.is-visuallyHidden), a')  
            birder = birder_tag.get_text(strip=True) if birder_tag else None
            english_name = li.find('span', class_='Species-common').get_text(strip=True)
            first_seen = time_tag['datetime']
            if 'sp.' in english_name or '/' in english_name:
                continue
            species_map[english_name] = f'{first_seen} / {birder}'
    return species_map

# Usage
file1 = 'dic_2025'
file2 = 'dic_2026'


file_1_counts = extract_species_counts(f'files/azuay_list_{file1}.html')
print(f'{file1} : {len(file_1_counts)} species')
file_2_counts = extract_species_counts(f'files/azuay_list_{file2}.html')
print(f'{file2} : {len(file_2_counts)} species')

taxo = ['Northern Giant-Hummingbird', 'Pacific Beardless-Tyrannulet', 'Paramo Horned Owl', 
        'Slate-throated Whitestart', 'Spectacled Whitestart', 'Warbling Masked Flowerpiercer',
        'Great Horned Owl', 'Masked Flowerpiercer', 'Slate-throated Redstart', 'Southern Beardless-Tyrannulet',
        'Spectacled Redstart', 'Giant Hummingbird']

new_species = []
removed_species = []
def compare_species_dicts(dict1, dict2):
    all_keys = set(dict1) | set(dict2)

    for key in sorted(all_keys):
        if key in taxo:
            continue
        val1 = dict1.get(key)
        val2 = dict2.get(key)

        if val1 != val2:
            if val1 is None:
                new_species.append(dict(species=key, first_seen=val2))
            if val2 is None:
                removed_species.append(dict(species=key, first_seen=val1))

compare_species_dicts(file_1_counts, file_2_counts)

print('REMOVED')
for species in removed_species:
    print(f"❌ {species['species']}({species['first_seen']})")
print('')
print('ADDED')
for species in new_species:
    print(f"✅ {species['species']} ({species['first_seen']})")
