# u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3: one Indonesian recipe, written to entry.txt.
import os

RECIPE = "Sate Maranggi Purwakarta requires slicing 500 grams of beef sirloin into bite-sized cubes and marinating them for 2 hours with a paste of 6 shallots, 3 garlic cloves, 3 cm ginger, 3 cm galangal, 2 tablespoons tamarind pulp, 3 tablespoons palm sugar, 1 teaspoon coriander, and 1 teaspoon salt. Thread the marinated beef tightly onto wooden skewers, ensuring each skewer holds a mix of lean meat and fat. Grill the skewers over a hot charcoal fire or in a heavy grill pan on high heat for 3 to 4 minutes per side, brushing generously with the leftover marinade until charred at the edges and juicy inside. Serve the smoky skewers immediately with a fresh relish of sliced shallots, bird's eye chillies, and tomatoes tossed in sweet soy sauce and lime juice. The charcoal smoke carries a sweet, tangy aroma, yielding charred, caramelized meat that bursts with savory, spicy, and citrusy flavors."

def main():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, 'entry.txt')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(RECIPE)

if __name__ == '__main__':
    main()
