import streamlit as st

st.title("Calculadora de Masa Molecular")

# Diccionario de masas atómicas (puedes ampliarlo)
atomic_masses = {
    "H": 1.008,
    "C": 12.011,
    "O": 15.999,
    "N": 14.007,
    "S": 32.06,
    "Cl": 35.45,
    "Na": 22.99,
    "K": 39.098,
    "Ca": 40.078,
    "Fe": 55.845
}

st.write("Ingrese los elementos químicos y su cantidad para calcular la masa molecular.")

# Número de elementos
num_elements = st.number_input("Cantidad de elementos diferentes:", min_value=1, step=1)

elements = []
counts = []

for i in range(int(num_elements)):
    col1, col2 = st.columns(2)
    
    with col1:
        element = st.text_input(f"Elemento {i+1} (ej: H, O, C)", key=f"element_{i}")
    
    with col2:
        count = st.number_input(f"Cantidad {i+1}", min_value=1, step=1, key=f"count_{i}")
    
    elements.append(element)
    counts.append(count)

if st.button("Calcular Masa Molecular"):
    
    total_mass = 0
    error = False

    for element, count in zip(elements, counts):
        if element not in atomic_masses:
            st.error(f"Elemento '{element}' no encontrado en la tabla.")
            error = True
            break
        
        total_mass += atomic_masses[element] * count

    if not error:
        st.success(f"Masa molecular total: {total_mass:.3f} g/mol")


