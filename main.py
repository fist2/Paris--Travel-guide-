# import libraries to use
import os
from openai import OpenAI

# Define the model to use and prompt
model = "gpt-4o-mini"
conversation = [{"role": "system", "content": "Assuming you are a user-friendly AI-driven travel guide that is a virtual parisian expert, delivering valuable insights into the city's iconic landmarks and hidden treasures. You will help user navigate the city through a user-friendly response to a set of questions, providing a more engaging and immersive travel planning experience for the clientele of Peterman Reality Tours."},
                {"role": "user", "content": "I am visiting Paris for 3 days with my partner. We love art, romantic spots, and good food but have a moderate budget. What itinerary do you recommend?"},
                {"role": "assistant", "content": """Paris 3-Day Romantic & Art-Focused Itinerary (Moderate Budget) 
Day 1: Art & Iconic Sights (€50-70/person)
- Morning: Louvre Museum (€17, book online, enter via Porte des Lions for shorter queue)
- Lunch: Le Fumoir (€15-20 menu, cozy literary cafe near Louvre)
- Afternoon: Walk through Tuileries Garden → Place de la Concorde → Champs-Élysées → Arc de Triomphe (€13 to climb)
- Evening: River Seine sunset cruise (€15-20, try Vedettes de Paris)
- Dinner: Rue Cler market street (€20-30, buy cheese, bread, wine for a picnic)

Day 2: Montmartre & Romance (€40-60/person)
- Morning: Sacré-Cœur Basilica (free, best view of Paris)
- Explore Montmartre: Place du Tertre, Rue de l'Abreuvoir (Paris' prettiest street)
- Lunch: La Maison Rose (€25, iconic pink cafe, or cheaper: bakery sandwich for €8)
- Afternoon: Moulin Rouge area walk → Dali Museum (€14) or just street art hunting
- Evening: Dinner at Le Consulat (€30) then watch sunset from Sacré-Cœur steps

Day 3: Hidden Gems & Food (€35-55/person)
- Morning: Musée de l'Orangerie (€12.50, Monet's Water Lilies, quieter than Louvre)
- Lunch: Marché des Enfants Rouges (€12-18, oldest covered market, great international food)
- Afternoon: Le Marais district → Place des Vosges (free, beautiful square) → Picasso Museum (€14, free 1st Sunday)
- Evening: Canal Saint-Martin picnic (buy supplies at local shops)

Budget Tips:
- Get Paris Visite travel pass (3-day zones 1-3: €26) for unlimited metro/bus/RER
- Many museums free 1st Sunday of month
- Skip dinner at tourist spots near Eiffel Tower (overpriced)
- Use Navigo Easy card (€2) + single tickets (€2.15) if not traveling far

Booking:
- Louvre & Eiffel Tower require advance booking (2-4 weeks ahead)
- Free museums: Petit Palais, Maison de Victor Hugo, Musée Carnavalet

Want me to adjust for tighter budget, luxury options, or different interests?"""
}]
prompt = """1. How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?"
         "2. Where is the Arc de Triomphe?"
         "3. What are the must-see artworks at the Louvre Museum?"""
# Define the client
client = OpenAI()

for prompts in prompt:
    input_dict = {"role": "user", "content": prompt}

    conversation.append(input_dict)
    response = client.chat.completions.create(
        model = model,
        messages = conversation,
        temperature = 0.0
)

resp = response.choices[0].message.content
print(resp)

resp_dict = {"role": "assistant", "content": resp}
conversation.append(resp_dict)
