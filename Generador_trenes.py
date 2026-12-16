import pandas as pd
import numpy as np

np.random.seed(42)

# 1. Cargar los 97 accidentes reales del archivo actualizado
archivo_origen = ".\\data\\raw\\Accidentes_de_trenes_actualizado.xlsx"
df_orig = pd.read_excel(archivo_origen, sheet_name="DataSet Ord")
df_dicc = pd.read_excel(archivo_origen, sheet_name="Diccionario")
df_notas = pd.read_excel(archivo_origen, sheet_name="Notas y limitaciones")

n_synth = 97  # 97 buenos viajes + 97 accidentes = 194 registros totales

# 2. Definir corredores, trenes (con su año de fabricación) y operadoras en España
corredores = [
    {
        "linea": "010 Madrid-Puerta de Atocha – Sevilla-Santa Justa (LAV)",
        "lugares": [
            "Tramo Madrid-Puerta de Atocha – Ciudad Real, PK 170+400",
            "Tramo Puertollano – Córdoba, PK 345+120",
            "Tramo Córdoba – Sevilla-Santa Justa, PK 470+800",
            "Estación de Córdoba, vía 2, PK 345+000"
        ],
        "servicio": "Viajeros (Alta Velocidad)",
        "modelos": [
            ("Talgo-Bombardier serie 102 (Pato), 12 coches, 318 plazas, tipo 330", 318, 300, "2004-2007"),
            ("Alstom serie 100, 8 coches, 347 plazas, tipo 300", 347, 300, "1991-1995"),
            ("Siemens serie 103 (Velaro E), 8 coches, 404 plazas, tipo 350", 404, 300, "2006-2008"),
            ("Hitachi-Bombardier ETR 1000 (Frecciarossa), 8 coches, 467 plazas", 467, 300, "2021-2022"),
        ],
        "admin": "Adif-AV",
        "operadoras": ["Renfe Viajeros", "Renfe Operadora", "Iryo", "Ouigo España"],
        "prefijo_tren": ["AVE 021", "AVLO 023", "IRYO 061", "OUIGO 065"]
    },
    {
        "linea": "050 Madrid-Puerta de Atocha – Barcelona-Sants (LAV)",
        "lugares": [
            "Tramo Guadalajara-Yebes – Calatayud, PK 221+300",
            "Tramo Zaragoza-Delicias – Lleida-Pirineus, PK 442+150",
            "Tramo Camp de Tarragona – Barcelona-Sants, PK 620+900",
            "Estación de Zaragoza-Delicias, vía 4, PK 306+700"
        ],
        "servicio": "Viajeros (Alta Velocidad)",
        "modelos": [
            ("Siemens serie 103 (Velaro E), 8 coches, 404 plazas, tipo 350", 404, 300, "2006-2008"),
            ("Talgo serie 112, 12 coches, 365 plazas, tipo 330", 365, 300, "2008-2011"),
            ("Alstom Euroduplex serie 100/TGV 2N2, doble piso, 509 plazas", 509, 300, "2011-2014"),
            ("Hitachi-Bombardier ETR 1000 (Frecciarossa), 8 coches, 467 plazas", 467, 300, "2021-2022"),
        ],
        "admin": "Adif-AV",
        "operadoras": ["Renfe Viajeros", "Renfe Operadora", "Iryo", "Ouigo España"],
        "prefijo_tren": ["AVE 031", "AVLO 033", "IRYO 063", "OUIGO 064"]
    },
    {
        "linea": "100 Madrid-Chamartín – Hendaya (tramo Villalba – Ávila – Valladolid)",
        "lugares": [
            "Tramo Pinar de Las Rozas – Villalba de Guadarrama, PK 37+800",
            "Tramo El Escorial – Zarzalejo, PK 54+200",
            "Estación de Medina del Campo, vía 1, PK 206+500",
            "Tramo Venta de Baños – Burgos Rosa Manzano, PK 312+400"
        ],
        "servicio": "Viajeros (Media Distancia)",
        "modelos": [
            ("Autopropulsado eléctrico serie 449, 5 coches, 263 plazas, tipo 160", 263, 160, "2008-2011"),
            ("Autopropulsado serie 470, 3 coches, 224 plazas, tipo 140", 224, 140, "1974-1985"),
            ("Talgo Alvia serie 130, 11 coches + 2 cabezas motrices, 299 plazas", 299, 200, "2006-2010"),
        ],
        "admin": "Adif",
        "operadoras": ["Renfe Operadora", "Renfe Viajeros"],
        "prefijo_tren": ["MD 180", "LD 041", "ALVIA 043"]
    },
    {
        "linea": "200 Madrid-Chamartín – Barcelona-Estació de França (Núcleo Cercanías/Rodalies)",
        "lugares": [
            "Tramo Atocha Cercanías – Nuevos Ministerios (túnel de Recoletos), PK 4+200",
            "Tramo El Prat de Llobregat – Barcelona-Sants, PK 672+100",
            "Estación de Sant Vicenç de Calders, vía 3, PK 618+900",
            "Tramo Alcalá de Henares – Guadalajara, PK 45+600"
        ],
        "servicio": "Viajeros (Cercanías)",
        "modelos": [
            ("Unidad eléctrica serie 446, 3 coches, 759 plazas (sentadas y de pie)", 759, 100, "1989-1993"),
            ("Unidad eléctrica serie 447, 3 coches, 702 plazas, tipo 120A", 702, 120, "1992-2001"),
            ("Unidad eléctrica Civia serie 465, 5 coches, 997 plazas, tipo 120", 997, 120, "2004-2010"),
            ("Unidad eléctrica dos pisos serie 450, 6 coches, 1008 plazas, tipo 140", 1008, 140, "1990-1994"),
        ],
        "admin": "Adif",
        "operadoras": ["Renfe Operadora", "Renfe Viajeros", "Renfe Operadora (Rodalies de Catalunya)", "Renfe Viajeros (Rodalies de Catalunya)"],
        "prefijo_tren": ["CERC 215", "ROD 254", "CERC 271"]
    },
    {
        "linea": "400 Alcázar de San Juan – Cádiz (tramo Córdoba – Sevilla – Jerez)",
        "lugares": [
            "Tramo Lora del Río – Sevilla-Santa Justa, PK 550+300",
            "Tramo Utrera – Jerez de la Frontera, PK 635+120",
            "Estación de Alcázar de San Juan, vía 4, PK 148+200",
            "Tramo Linares-Baeza – Espeluy, PK 325+600"
        ],
        "servicio": "Viajeros (Larga Distancia)",
        "modelos": [
            ("Locomotora serie 252 + composición Talgo VII, 9 coches, 280 plazas", 280, 160, "1991-1993"),
            ("Talgo Alvia serie 130, 11 coches + 2 cabezas motrices, 299 plazas", 299, 160, "2006-2010"),
            ("Autopropulsado eléctrico serie 449, 5 coches, 263 plazas, tipo 160", 263, 160, "2008-2011"),
        ],
        "admin": "Adif",
        "operadoras": ["Renfe Operadora", "Renfe Viajeros"],
        "prefijo_tren": ["LD 002", "IC 093", "MD 130"]
    },
    {
        "linea": "600 Valencia-Nord – Sant Vicenç de Calders (Corredor Mediterráneo)",
        "lugares": [
            "Tramo Sagunto – Castelló de la Plana, PK 48+900",
            "Tramo Benicarló-Peñíscola – L'Aldea-Amposta, PK 162+400",
            "Estación de Tarragona, vía 2, PK 275+800",
            "Tramo Valencia-Fuente de San Luis – Xàtiva, PK 38+100"
        ],
        "servicio": "Mercancías",
        "modelos": [
            ("Locomotora eléctrica serie 253 + 22 vagones portacontenedores MC, 1.180 t", 0, 100, "2008-2010"),
            ("Locomotora diésel serie 335 (Vossloh) + 18 vagones plataforma Sgnss, 1.050 t", 0, 100, "2006-2008"),
            ("Locomotora eléctrica serie 251 + 16 vagones bobineros Shimmns, 1.240 t", 0, 100, "1982-1984"),
            ("Locomotora Euro 6000 (serie 256) + 24 vagones intermodales, 1.350 t", 0, 100, "2021-2023"),
        ],
        "admin": "Adif",
        "operadoras": ["Renfe Mercancías", "Captrain España", "Transfesa Rail", "Continental Rail", "Logitren"],
        "prefijo_tren": ["MERC 81", "MERC 90", "MERC 95"]
    },
    {
        "linea": "11 Ferrol – Gijón (Red de Ancho Métrico)",
        "lugares": [
            "Tramo Ferrol – Ortigueira, PK 42+300",
            "Tramo Ribadeo – Luarca, PK 178+500",
            "Tramo Pravia – Oviedo, PK 285+100",
            "Estación de Gijón Sanz Crespo, vía 3, PK 319+800"
        ],
        "servicio": "Viajeros (Cercanías, ancho métrico)",
        "modelos": [
            ("Unidad eléctrica serie 3600 (ancho métrico), 2 coches, 220 plazas", 220, 80, "2006-2007"),
            ("Unidad diésel serie 2700 (ancho métrico), 2 coches, 210 plazas", 210, 90, "2009-2011"),
            ("Unidad eléctrica serie 3800 (ancho métrico), 3 coches, 330 plazas", 330, 80, "1992-1995"),
        ],
        "admin": "Adif (Red de Ancho Métrico)",
        "operadoras": ["Renfe Operadora (ancho métrico)", "Renfe Viajeros (RAM)", "Feve (Ferrocarriles de Vía Estrecha)"],
        "prefijo_tren": ["RAM 74", "CERC 71", "REG 76"]
    }
]

start_ts = pd.Timestamp("2010-01-01").value // 10**9
end_ts = pd.Timestamp("2024-12-31").value // 10**9
dates = pd.to_datetime(np.random.randint(start_ts, end_ts, size=n_synth), unit="s").normalize()

hours_weights = np.array([
    0.01, 0.01, 0.01, 0.01, 0.015, 0.03,
    0.06, 0.08, 0.085, 0.07, 0.06, 0.06,
    0.06, 0.06, 0.06, 0.06, 0.065, 0.07,
    0.07, 0.06, 0.045, 0.03, 0.02, 0.01
])
hours_weights = hours_weights / hours_weights.sum()
corridor_weights = [0.16, 0.17, 0.14, 0.24, 0.11, 0.12, 0.06]

# 3. Generar los 97 registros de buenos viajes
synth_rows = []
for i in range(n_synth):
    fecha = dates[i]
    year = fecha.year
    corr = corredores[np.random.choice(len(corredores), p=corridor_weights)]

    if corr["servicio"] == "Viajeros (Alta Velocidad)":
        if year < 2021:
            operadora = "Renfe Operadora" if year < 2014 else np.random.choice(["Renfe Operadora", "Renfe Viajeros"])
            pref = np.random.choice(["AVE 021", "AVE 031"])
        elif year == 2021:
            operadora = np.random.choice(["Renfe Viajeros", "Ouigo España"], p=[0.85, 0.15])
            pref = "OUIGO 065" if "Ouigo" in operadora else "AVE 031"
        else:
            operadora = np.random.choice(["Renfe Viajeros", "Iryo", "Ouigo España"], p=[0.65, 0.20, 0.15])
            pref = "IRYO 061" if "Iryo" in operadora else ("OUIGO 065" if "Ouigo" in operadora else np.random.choice(["AVE 021", "AVLO 033"]))
        admin = corr["admin"]
    elif "ancho métrico" in corr["servicio"]:
        if year < 2013:
            operadora = "Feve (Ferrocarriles de Vía Estrecha)"
            admin = "Feve (administrador de su red de ancho métrico)"
        else:
            operadora = np.random.choice(["Renfe Operadora (red de ancho métrico, antes Feve)", "Renfe Viajeros (RAM)"])
            admin = "Adif (Red de Ancho Métrico, antes Feve)"
        pref = np.random.choice(corr["prefijo_tren"])
    else:
        operadora = "Renfe Operadora" if (year < 2014 and "Renfe" in corr["operadoras"][0]) else np.random.choice(corr["operadoras"])
        admin = corr["admin"]
        pref = np.random.choice(corr["prefijo_tren"])

    lugar = np.random.choice(corr["lugares"])
    modelo, cap_plazas, vel_max, anio_fab = corr["modelos"][np.random.randint(len(corr["modelos"]))]

    # Mantener proporción realista de nulos en 'año fabricación' (~55% sin dato, coherente con el dataset original)
    anio_fab_val = anio_fab if np.random.rand() < 0.45 else np.nan

    hr = np.random.choice(24, p=hours_weights)
    if corr["servicio"] == "Mercancías" and np.random.rand() < 0.45:
        hr = np.random.choice([0, 1, 2, 3, 4, 5, 22, 23])
    mn, sc = np.random.randint(0, 60), np.random.randint(0, 60)
    hora_str = f"{hr:02d}:{mn:02d}:{sc:02d}" if np.random.rand() < 0.6 else f"{hr:02d}:{mn:02d}"

    vel_tren = round(float(np.random.uniform(0.65 * vel_max, 0.98 * vel_max)), 1)

    if corr["servicio"] == "Mercancías":
        cap_val, nota_cap, viajeros = np.nan, "No consta (tren de mercancías)", 0.0
    else:
        cap_val = float(cap_plazas) if np.random.rand() < 0.70 else np.nan
        nota_cap = f"{cap_plazas} plazas según ficha técnica" if not np.isnan(cap_val) else "No consta"
        viajeros = float(int(np.random.uniform(0.25, 0.92) * cap_plazas)) if np.random.rand() < 0.85 else np.nan

    n_personal = float(np.random.choice([1, 2], p=[0.78, 0.22]))
    if np.random.rand() < 0.65:
        antig_meses = float(int(np.random.gamma(shape=3.0, scale=42.0)) + 6)
        exp_txt = f"Maquinista titular con {int(antig_meses)} meses de antigüedad y habilitaciones en vigor"
    else:
        antig_meses = np.nan
        exp_txt = "No consta (título B y habilitaciones al día)"

    train_num = f"{pref}{np.random.randint(10, 99)}"

    synth_rows.append({
        "ID": f"V{i+1:02d}",
        "Informe CIAF": "No aplica",
        "Fecha": fecha,
        "Hora": hora_str,
        "Lugar": lugar,
        "Línea / ubicación": corr["linea"],
        "Tipo de accidente": "Sin accidente (Buen viaje)",
        "Compañía ferroviaria": operadora,
        "Admin. de infraestructura": admin,
        "Tren(es) implicado(s)": f"Tren {train_num}",
        "Modelo de tren": modelo,
        "año fabricación": anio_fab_val,
        "año fabricación IA": np.nan,
        "Tipo de servicio": corr["servicio"],
        "Capacidad máx. (plazas)": cap_val,
        "Nota capacidad": nota_cap,
        "Viajeros a bordo": viajeros,
        "Vel. máx. del tramo (km/h)": float(vel_max),
        "Nota vel. máx.": f"{vel_max} km/h en el tramo, circulación normal",
        "Vel. del tren en el accidente (km/h)": vel_tren,
        "Nota vel. tren": f"{vel_tren} km/h velocidad media de crucero registrada (sin incidencias)",
        "Nº personal ferroviario citado": n_personal,
        "Detalle del personal": f"Maquinista del tren {train_num} ({operadora})",
        "Experiencia del conductor / operario (texto)": exp_txt,
        "Antigüedad conductor (meses)": antig_meses,
        "Fallecidos": 0,
        "Heridos": 0,
        "Nota víctimas": "Sin víctimas (trayecto completado con normalidad)",
        "Causa según el informe": "Sin incidente — circulación normal según horario previsto",
        "Factores contribuyentes": "Ninguno",
        "Factores sistémicos": "Ninguno",
        "Sección de origen en el PDF": "Registro sintético de operación normal",
        "Categoría de causa (a completar)": "sin incidente",
        "Subcategoría (a completar)": "circulación normal"
    })

# 4. Combinar, ordenar cronológicamente y exportar
df_full = pd.concat([df_orig, pd.DataFrame(synth_rows)], ignore_index=True)
df_full = df_full.sort_values(by=["Fecha", "ID"], ascending=[True, True]).reset_index(drop=True)

df_full.to_csv(".\\data\\raw\\Dataset_Trenes_Espana.csv", index=False, encoding="utf-8-sig")
with pd.ExcelWriter(".\\data\\raw\\Dataset_Trenes_Espana.xlsx", engine="openpyxl") as writer:
    df_full.to_excel(writer, sheet_name="Dataset_194", index=False)
    df_dicc.to_excel(writer, sheet_name="Diccionario", index=False)
    df_notas.to_excel(writer, sheet_name="Notas y limitaciones", index=False)

print(f"Archivos creados correctamente: {len(df_full)} filas x {df_full.shape[1]} columnas (97 accidentes + 97 buenos viajes).")