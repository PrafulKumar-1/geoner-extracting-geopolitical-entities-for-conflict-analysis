import spacy
import random

# Load a pre-trained spaCy model (you might need to download one, e.g., 'en_core_web_sm')
# python -m spacy download en_core_web_sm
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading en_core_web_sm model...")
    import spacy.cli
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def create_synthetic_data(num_samples=5):
    """Generates synthetic news articles for testing."""
    countries = ["USA", "China", "Russia", "Germany", "France", "UK", "India", "Japan", "Canada", "Brazil"]
    regions = ["Middle East", "Eastern Europe", "Southeast Asia", "South America", "Central Africa"]
    organizations = ["NATO", "EU", "UN", "ASEAN", "OPEC"]
    events = ["conflict", "agreement", "meeting", "tension", "negotiation"]

    data = []
    for _ in range(num_samples):
        country1 = random.choice(countries)
        country2 = random.choice([c for c in countries if c != country1])
        region = random.choice(regions)
        organization = random.choice(organizations)
        event = random.choice(events)

        article = f"Tensions rise between {country1} and {country2} in the {region} region. " \
                  f"The {organization} is attempting to mediate the {event}."
        data.append(article)
    return data

def extract_geo_entities(text):
    """Extracts geopolitical entities (countries, regions, organizations) from text."""
    doc = nlp(text)
    geo_entities = []
    for ent in doc.ents:
        if ent.label_ in ["GPE", "LOC", "ORG"]:  # GPE: Geopolitical Entity, LOC: Location, ORG: Organization
            geo_entities.append((ent.text, ent.label_))
    return geo_entities

def main():
    """Main function to demonstrate the GeoNER system."""
    synthetic_data = create_synthetic_data()

    for i, article in enumerate(synthetic_data):
        print(f"Article {i+1}: {article}")
        entities = extract_geo_entities(article)
        print("Extracted Entities:")
        for entity, label in entities:
            print(f"- {entity} ({label})")
        print("-" * 20)

if __name__ == "__main__":
    main()