import pandas as pd
import streamlit as st

st.set_page_config(page_title="Kalkulator oszczędności", page_icon="💰")

BELKA = 0.19  # podatek od zysków kapitałowych

# --- panel boczny z parametrami ---
st.sidebar.header("Ustawienia")
start = st.sidebar.number_input("Kwota startowa (zł)", min_value=0, value=5000, step=500)
monthly = st.sidebar.slider("Miesięczna wpłata (zł)", 0, 5000, 500, step=50)
rate = st.sidebar.slider("Roczne oprocentowanie (%)", 0.0, 15.0, 6.0, step=0.1)
years = st.sidebar.slider("Czas oszczędzania (lata)", 1, 40, 10)
belka = st.sidebar.checkbox("Odejmij podatek Belki (19%)", value=True)

# --- symulacja miesiąc po miesiącu ---
balance = float(start)
deposited = float(start)
rows = []
for month in range(1, years * 12 + 1):
    interest = balance * rate / 100 / 12
    if belka:
        interest *= 1 - BELKA
    balance += interest + monthly
    deposited += monthly
    if month % 12 == 0:
        rows.append({
            "Rok": month // 12,
            "Wpłacony kapitał": deposited,
            "Zysk": balance - deposited,
        })

df = pd.DataFrame(rows).set_index("Rok")
profit = balance - deposited
profit_pct = profit / deposited * 100 if deposited else 0.0

# --- strona główna ---
st.title("💰 Szybki Kalkulator Oszczędnościv2")
st.write("Zmieniaj parametry w panelu po lewej i sprawdzaj, jak rośnie kapitał.")

c1, c2, c3 = st.columns(3)
c1.metric("Kwota końcowa", f"{balance:,.2f} zł")
c2.metric("Wpłacono łącznie", f"{deposited:,.2f} zł")
c3.metric("Czysty zysk", f"{profit:,.2f} zł", f"{profit_pct:+.1f}%")

st.subheader("Wzrost kapitału w czasie")
st.area_chart(df, color=["#1f77b4", "#a6cff0"])

st.caption("Obliczenia orientacyjne: odsetki naliczane co miesiąc, wpłata na koniec "
           "miesiąca, podatek Belki odejmowany od odsetek co miesiąc.")
