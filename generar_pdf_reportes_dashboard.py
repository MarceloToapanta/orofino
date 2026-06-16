from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import math

import matplotlib.pyplot as plt
import numpy as np
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


@dataclass
class ReportSpec:
    fase: str
    titulo: str
    objetivo: str
    fuente_datos: str
    logica: str
    idea_widget: str
    lectura: str
    chart_kind: str


REPORTES: list[ReportSpec] = [
    ReportSpec(
        fase="Fase 1 (imprescindibles)",
        titulo="Dashboard ejecutivo",
        objetivo=(
            "Vista resumen para dirección: volumen de pipeline, ingresos estimados, "
            "tasa de conversión general y alertas operativas."
        ),
        fuente_datos=(
            "CRM (contactos, deals), automatización de marketing (emails), "
            "actividad comercial (tareas/llamadas) y analítica web."
        ),
        logica=(
            "Agregación diaria/semanal con comparativo vs periodo anterior. "
            "Se recomienda snapshot diario de KPIs para carga rápida."
        ),
        idea_widget=(
            "Widget de tipo mosaico con 4 KPI cards arriba y gráfico combinado abajo. "
            "Tamaño sugerido: 2x2 celdas con soporte de resize y drag-and-drop."
        ),
        lectura=(
            "La barra muestra contactos nuevos por semana y la línea la conversión. "
            "Si suben barras y cae línea, hay volumen sin calidad."
        ),
        chart_kind="combo_kpi",
    ),
    ReportSpec(
        fase="Fase 1 (imprescindibles)",
        titulo="Evolución de contactos",
        objetivo="Monitorear crecimiento neto de contactos y su tendencia histórica.",
        fuente_datos=(
            "Tabla de contactos del CRM con fecha de alta, estado y fecha de última actividad."
        ),
        logica=(
            "Serie temporal por día/semana/mes con altas, bajas y saldo neto. "
            "Permitir filtro por segmento o fuente."
        ),
        idea_widget=(
            "Widget line chart ancho (3x1) para comparar curvas de altas y bajas; "
            "tooltip con variación porcentual."
        ),
        lectura=(
            "Cruce entre línea de altas y bajas anticipa estancamiento. "
            "El área entre curvas representa crecimiento real."
        ),
        chart_kind="line_growth",
    ),
    ReportSpec(
        fase="Fase 1 (imprescindibles)",
        titulo="Productividad del equipo",
        objetivo=(
            "Medir output del equipo comercial: actividades ejecutadas, cumplimiento y efectividad."
        ),
        fuente_datos=(
            "CRM tasks/events, logs de llamadas, reuniones y notas por usuario."
        ),
        logica=(
            "Cálculo por agente y por semana: actividades planificadas vs realizadas, "
            "más tasa de avance de oportunidad."
        ),
        idea_widget=(
            "Widget apilado por representante (2x2), con selector de equipo/región."
        ),
        lectura=(
            "Cada barra divide actividades completadas y pendientes por agente. "
            "Detecta desbalance de carga y cuellos de botella."
        ),
        chart_kind="stacked_team",
    ),
    ReportSpec(
        fase="Fase 1 (imprescindibles)",
        titulo="Actividades pendientes",
        objetivo="Visualizar backlog operativo y riesgo por vencimiento.",
        fuente_datos=(
            "Módulo de tareas del CRM con fecha de vencimiento, prioridad y responsable."
        ),
        logica=(
            "Clasificar tareas por estado temporal: en plazo, vence hoy, vencida 1-7 días, "
            "vencida >7 días."
        ),
        idea_widget=(
            "Widget barra horizontal (1x2) o tabla semaforizada con orden por criticidad."
        ),
        lectura=(
            "La zona roja indica urgencia. Priorizar primero tareas críticas de alto valor de negocio."
        ),
        chart_kind="pending_barh",
    ),
    ReportSpec(
        fase="Fase 1 (imprescindibles)",
        titulo="Rendimiento de emails",
        objetivo=(
            "Evaluar performance de campañas y automatizaciones por etapa del funnel."
        ),
        fuente_datos=(
            "Plataforma de email marketing: envíos, entregas, aperturas, clics, rebotes y bajas."
        ),
        logica=(
            "Métricas por campaña y cohorte temporal: open rate, CTR, CTOR, bounce y unsub."
        ),
        idea_widget=(
            "Widget combinado (2x2) con barras de volumen y líneas de tasas."
        ),
        lectura=(
            "Comparar volumen enviado vs tasas de apertura/clic. "
            "CTR bajo con aperturas altas sugiere problema de contenido/CTA."
        ),
        chart_kind="email_combo",
    ),
    ReportSpec(
        fase="Fase 1 (imprescindibles)",
        titulo="Contactos inactivos",
        objetivo="Detectar contactos sin interacción para planes de reactivación.",
        fuente_datos=(
            "CRM + tracking de actividad (emails, web, llamadas) con timestamp del último evento."
        ),
        logica=(
            "Cálculo de días desde última interacción y segmentación por buckets de inactividad."
        ),
        idea_widget=(
            "Widget tipo histograma con filtros por owner, industria y ciclo de vida."
        ),
        lectura=(
            "Concentración en buckets de 60+ días indica riesgo de pérdida de pipeline."
        ),
        chart_kind="inactive_hist",
    ),
    ReportSpec(
        fase="Fase 2",
        titulo="Embudo de conversión",
        objetivo="Entender el paso entre etapas del viaje comercial/marketing.",
        fuente_datos=(
            "Estados históricos de lead/opportunity y eventos de cambio de etapa."
        ),
        logica=(
            "Conversión etapa a etapa y pérdida acumulada por periodo y segmento."
        ),
        idea_widget=(
            "Widget funnel vertical u horizontal (2x2) con toggle por producto/canal."
        ),
        lectura=(
            "El estrechamiento abrupto marca fricción del proceso. "
            "Acompañar con tasa de caída por etapa."
        ),
        chart_kind="funnel",
    ),
    ReportSpec(
        fase="Fase 2",
        titulo="Fuentes de adquisición",
        objetivo="Comparar calidad y volumen de leads por canal de entrada.",
        fuente_datos=(
            "UTMs, analytics web, campañas pagas, referrals y origen en CRM."
        ),
        logica=(
            "Agrupar por source/medium/campaign y calcular CAC aproximado y conversión a SQL/venta."
        ),
        idea_widget=(
            "Widget barras ordenadas (2x1) + mini tabla de costo por canal."
        ),
        lectura=(
            "Canales con mucho volumen pero baja conversión requieren optimización de targeting."
        ),
        chart_kind="acquisition_bar",
    ),
    ReportSpec(
        fase="Fase 2",
        titulo="Engagement de contactos",
        objetivo="Medir intensidad y frecuencia de interacción por contacto/segmento.",
        fuente_datos=(
            "Eventos de interacción multicanal: email, web, reuniones, mensajes y descargas."
        ),
        logica=(
            "Score ponderado por tipo de evento + decaimiento temporal para priorización reciente."
        ),
        idea_widget=(
            "Widget scatter (2x2) con eje X recencia y eje Y score de engagement."
        ),
        lectura=(
            "Cuadrante superior izquierdo = alta interacción reciente (oportunidad de cierre)."
        ),
        chart_kind="engagement_scatter",
    ),
    ReportSpec(
        fase="Fase 2",
        titulo="Top páginas web",
        objetivo="Identificar contenido con mayor impacto en conversión.",
        fuente_datos=(
            "Web analytics (pageviews, tiempo, conversion events) y atribución hacia CRM."
        ),
        logica=(
            "Ranking de URLs por visitas calificadas y tasa de conversión asistida."
        ),
        idea_widget=(
            "Widget barra horizontal (2x1), con posibilidad de drill-down por dispositivo."
        ),
        lectura=(
            "Páginas con alto tráfico y baja conversión piden mejoras de UX o CTA."
        ),
        chart_kind="top_pages",
    ),
    ReportSpec(
        fase="Fase 2",
        titulo="Empresas más activas",
        objetivo="Priorizar cuentas (ABM) según actividad combinada de sus contactos.",
        fuente_datos=(
            "Cuenta-empresa del CRM + eventos de todos sus contactos asociados."
        ),
        logica=(
            "Índice de actividad por empresa: volumen de eventos * peso por intención."
        ),
        idea_widget=(
            "Widget heatmap (2x2) empresa vs tipo de interacción para detectar patrones."
        ),
        lectura=(
            "Filas más intensas indican cuentas calientes; columnas dominantes muestran tipo de interés."
        ),
        chart_kind="company_heatmap",
    ),
    ReportSpec(
        fase="Fase 3 (más avanzado)",
        titulo="Mejores horarios de envío",
        objetivo="Optimizar timing de campañas según probabilidad de apertura/clic.",
        fuente_datos=(
            "Histórico de envíos con timestamp, zona horaria, aperturas y clics por segmento."
        ),
        logica=(
            "Matriz día-hora con open/click rate ajustado por volumen mínimo."
        ),
        idea_widget=(
            "Widget heatmap semanal (3x2) con selector por país/segmento."
        ),
        lectura=(
            "Celdas más calientes señalan ventanas recomendadas de envío para maximizar respuesta."
        ),
        chart_kind="sendtime_heatmap",
    ),
    ReportSpec(
        fase="Fase 3 (más avanzado)",
        titulo="Segmentos más rentables",
        objetivo="Detectar segmentos con mejor relación ingreso/costo.",
        fuente_datos=(
            "CRM (ventas), finanzas (margen/costo), marketing (gasto por segmento)."
        ),
        logica=(
            "Rentabilidad = ingresos netos - costo total; comparar con tamaño del segmento."
        ),
        idea_widget=(
            "Widget burbujas (2x2): eje X costo, eje Y ingreso, tamaño por margen."
        ),
        lectura=(
            "Burbujas arriba-izquierda son segmentos ideales (alto ingreso con costo controlado)."
        ),
        chart_kind="segments_bubble",
    ),
    ReportSpec(
        fase="Fase 3 (más avanzado)",
        titulo="Scoring de contactos",
        objetivo="Priorizar leads por probabilidad de avance a oportunidad/venta.",
        fuente_datos=(
            "Características de contacto, histórico de comportamiento y resultados comerciales."
        ),
        logica=(
            "Modelo de scoring (reglas o ML) con normalización 0-100 y umbrales MQL/SQL."
        ),
        idea_widget=(
            "Widget histograma (2x1) con bandas de color por nivel de prioridad."
        ),
        lectura=(
            "Distribución desplazada a puntajes bajos sugiere revisar captación o criterios del score."
        ),
        chart_kind="lead_scoring",
    ),
    ReportSpec(
        fase="Fase 3 (más avanzado)",
        titulo="Predicción de abandono (IA)",
        objetivo=(
            "Estimar riesgo de churn para activar playbooks de retención antes de la caída."
        ),
        fuente_datos=(
            "Histórico de churn/no churn, uso de producto, soporte, facturación y engagement."
        ),
        logica=(
            "Modelo supervisado que produce probabilidad de abandono y segmentos de riesgo."
        ),
        idea_widget=(
            "Widget doble: curva ROC/calibración + barra por buckets de riesgo (3x2)."
        ),
        lectura=(
            "Mayor concentración en bucket alto exige acciones de éxito del cliente "
            "y validación de variables explicativas."
        ),
        chart_kind="churn_pred",
    ),
]


def _style_ax(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.2, linestyle="--")


def create_chart(report: ReportSpec, output_path: Path, seed: int) -> None:
    rng = np.random.default_rng(seed)
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(9, 4.6), dpi=120)

    if report.chart_kind == "combo_kpi":
        semanas = np.arange(1, 13)
        contactos = rng.integers(110, 270, size=12)
        conv = rng.uniform(0.11, 0.23, size=12)
        ax.bar(semanas, contactos, color="#4F81BD", alpha=0.85, label="Contactos nuevos")
        ax.set_xlabel("Semana")
        ax.set_ylabel("Contactos")
        ax2 = ax.twinx()
        ax2.plot(semanas, conv * 100, color="#C0504D", marker="o", linewidth=2.0, label="Conversión (%)")
        ax2.set_ylabel("Conversión (%)")
        ax.set_title("Resumen semanal de volumen y conversión")
        ax.legend(loc="upper left")
        ax2.legend(loc="upper right")
        _style_ax(ax)
    elif report.chart_kind == "line_growth":
        meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
        altas = np.cumsum(rng.integers(35, 80, size=12)) + 400
        bajas = np.cumsum(rng.integers(18, 40, size=12)) + 200
        ax.plot(meses, altas, marker="o", linewidth=2, color="#2E75B6", label="Altas acumuladas")
        ax.plot(meses, bajas, marker="o", linewidth=2, color="#A5A5A5", label="Bajas acumuladas")
        ax.fill_between(meses, altas, bajas, color="#9DC3E6", alpha=0.25)
        ax.set_title("Evolución anual de la base de contactos")
        ax.set_ylabel("Contactos acumulados")
        ax.legend()
        _style_ax(ax)
    elif report.chart_kind == "stacked_team":
        reps = ["Ana", "Luis", "Carla", "Mateo", "Sofía"]
        done = rng.integers(35, 75, size=5)
        pending = rng.integers(8, 24, size=5)
        ax.bar(reps, done, color="#70AD47", label="Completadas")
        ax.bar(reps, pending, bottom=done, color="#FFC000", label="Pendientes")
        ax.set_title("Productividad por representante")
        ax.set_ylabel("Actividades semanales")
        ax.legend()
        _style_ax(ax)
    elif report.chart_kind == "pending_barh":
        estados = ["En plazo", "Vence hoy", "Vencida 1-7d", "Vencida +7d"]
        valores = np.array([64, 29, 22, 14])
        colores = ["#70AD47", "#FFD966", "#F4B183", "#C00000"]
        ax.barh(estados, valores, color=colores)
        ax.set_title("Backlog de actividades por criticidad")
        ax.set_xlabel("Cantidad de tareas")
        for i, v in enumerate(valores):
            ax.text(v + 1, i, str(v), va="center", fontsize=9)
        ax.grid(axis="x", alpha=0.2, linestyle="--")
    elif report.chart_kind == "email_combo":
        camp = ["Camp A", "Camp B", "Camp C", "Camp D", "Camp E"]
        enviados = rng.integers(4000, 9000, size=5)
        open_rate = rng.uniform(0.22, 0.42, size=5) * 100
        ctr = rng.uniform(0.03, 0.11, size=5) * 100
        x = np.arange(len(camp))
        ax.bar(x, enviados, color="#5B9BD5", label="Enviados")
        ax.set_xticks(x)
        ax.set_xticklabels(camp)
        ax.set_ylabel("Enviados")
        ax2 = ax.twinx()
        ax2.plot(x, open_rate, color="#ED7D31", marker="o", label="Open rate %")
        ax2.plot(x, ctr, color="#A5A5A5", marker="o", label="CTR %")
        ax2.set_ylabel("Tasa (%)")
        ax.set_title("Volumen y tasa de respuesta por campaña")
        ax.legend(loc="upper left")
        ax2.legend(loc="upper right")
        _style_ax(ax)
    elif report.chart_kind == "inactive_hist":
        datos = np.clip(rng.gamma(shape=2.0, scale=20.0, size=550), 0, 180)
        ax.hist(datos, bins=[0, 15, 30, 45, 60, 90, 120, 180], color="#C55A11", alpha=0.85)
        ax.set_title("Distribución de días sin actividad")
        ax.set_xlabel("Días desde última interacción")
        ax.set_ylabel("Número de contactos")
        _style_ax(ax)
    elif report.chart_kind == "funnel":
        etapas = ["Visitas", "Leads", "MQL", "SQL", "Oportunidades", "Clientes"]
        valores = np.array([12000, 2800, 1450, 780, 340, 165])
        y = np.arange(len(etapas))
        ax.barh(y, valores, color="#4472C4", alpha=0.88)
        ax.set_yticks(y)
        ax.set_yticklabels(etapas)
        ax.invert_yaxis()
        for i, v in enumerate(valores):
            ax.text(v + 120, i, f"{v:,}".replace(",", "."), va="center", fontsize=9)
        ax.set_title("Embudo de conversión mensual")
        ax.set_xlabel("Volumen por etapa")
        ax.grid(axis="x", alpha=0.2, linestyle="--")
    elif report.chart_kind == "acquisition_bar":
        fuentes = ["Orgánico", "Paid Search", "Social", "Referral", "Directo", "Partners"]
        leads = rng.integers(120, 480, size=len(fuentes))
        calidad = rng.uniform(0.12, 0.36, size=len(fuentes)) * 100
        idx = np.argsort(leads)
        fuentes = np.array(fuentes)[idx]
        leads = leads[idx]
        calidad = calidad[idx]
        ax.barh(fuentes, leads, color="#2F5597", alpha=0.9, label="Leads")
        ax2 = ax.twiny()
        ax2.plot(calidad, np.arange(len(fuentes)), color="#70AD47", marker="o", label="Conv. a SQL %")
        ax.set_title("Volumen y calidad por fuente de adquisición")
        ax.set_xlabel("Leads")
        ax2.set_xlabel("Conversión SQL (%)")
        ax.grid(axis="x", alpha=0.2, linestyle="--")
    elif report.chart_kind == "engagement_scatter":
        recencia = rng.uniform(0, 30, 220)
        score = np.clip(100 - recencia * 2.2 + rng.normal(0, 12, size=220), 0, 100)
        tamaño = rng.integers(25, 180, size=220)
        sc = ax.scatter(recencia, score, s=tamaño, alpha=0.45, c=score, cmap="viridis")
        ax.set_title("Engagement vs recencia de contacto")
        ax.set_xlabel("Días desde última interacción")
        ax.set_ylabel("Score de engagement")
        fig.colorbar(sc, ax=ax, label="Nivel engagement")
        _style_ax(ax)
    elif report.chart_kind == "top_pages":
        paginas = ["/pricing", "/demo", "/blog/ia-crm", "/casos-exito", "/integraciones", "/contacto"]
        conv = rng.uniform(0.015, 0.11, size=len(paginas)) * 100
        sort_idx = np.argsort(conv)
        paginas = np.array(paginas)[sort_idx]
        conv = conv[sort_idx]
        ax.barh(paginas, conv, color="#8064A2")
        ax.set_title("Top páginas por tasa de conversión asistida")
        ax.set_xlabel("Conversión asistida (%)")
        ax.grid(axis="x", alpha=0.2, linestyle="--")
    elif report.chart_kind == "company_heatmap":
        empresas = ["Acme", "Northwind", "Globex", "Initech", "Soylent", "Umbrella"]
        eventos = ["Email", "Web", "Reunión", "Demo", "Soporte"]
        matriz = rng.integers(5, 90, size=(len(empresas), len(eventos)))
        im = ax.imshow(matriz, cmap="YlOrRd")
        ax.set_xticks(np.arange(len(eventos)))
        ax.set_yticks(np.arange(len(empresas)))
        ax.set_xticklabels(eventos)
        ax.set_yticklabels(empresas)
        ax.set_title("Intensidad de actividad por empresa")
        for i in range(len(empresas)):
            for j in range(len(eventos)):
                ax.text(j, i, matriz[i, j], ha="center", va="center", fontsize=8, color="#333333")
        fig.colorbar(im, ax=ax, label="Eventos ponderados")
    elif report.chart_kind == "sendtime_heatmap":
        dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
        horas = [f"{h}:00" for h in [8, 10, 12, 14, 16, 18, 20]]
        base = rng.uniform(0.08, 0.32, size=(len(horas), len(dias)))
        for i in range(len(horas)):
            for j in range(len(dias)):
                ajuste = 0.06 * math.exp(-((i - 2.8) ** 2 + (j - 2.2) ** 2) / 7.0)
                base[i, j] += ajuste
        im = ax.imshow(base * 100, cmap="GnBu")
        ax.set_xticks(np.arange(len(dias)))
        ax.set_yticks(np.arange(len(horas)))
        ax.set_xticklabels(dias)
        ax.set_yticklabels(horas)
        ax.set_title("Open rate por día y horario de envío")
        for i in range(len(horas)):
            for j in range(len(dias)):
                ax.text(j, i, f"{base[i, j]*100:.1f}", ha="center", va="center", fontsize=7)
        fig.colorbar(im, ax=ax, label="Open rate (%)")
    elif report.chart_kind == "segments_bubble":
        segmentos = ["SMB", "MidMarket", "Enterprise", "Ecommerce", "Educación", "Fintech", "Retail"]
        costo = rng.uniform(12, 80, size=len(segmentos))
        ingreso = costo * rng.uniform(1.5, 3.6, size=len(segmentos))
        margen = (ingreso - costo) * rng.uniform(80, 160, size=len(segmentos))
        scatter = ax.scatter(costo, ingreso, s=margen, alpha=0.5, c=ingreso / costo, cmap="plasma")
        for i, seg in enumerate(segmentos):
            ax.text(costo[i] + 0.8, ingreso[i] + 0.8, seg, fontsize=8)
        ax.set_title("Rentabilidad por segmento")
        ax.set_xlabel("Costo promedio de adquisición (k USD)")
        ax.set_ylabel("Ingreso promedio (k USD)")
        fig.colorbar(scatter, ax=ax, label="Relación Ingreso/Costo")
        _style_ax(ax)
    elif report.chart_kind == "lead_scoring":
        scores = np.clip(rng.normal(loc=58, scale=18, size=700), 0, 100)
        bins = np.arange(0, 105, 5)
        ax.hist(scores, bins=bins, color="#4BACC6", alpha=0.85)
        ax.axvspan(0, 40, color="#F2DCDB", alpha=0.5, label="Frío")
        ax.axvspan(40, 70, color="#FFF2CC", alpha=0.4, label="Templado")
        ax.axvspan(70, 100, color="#D9EAD3", alpha=0.4, label="Caliente")
        ax.set_title("Distribución de scoring de contactos")
        ax.set_xlabel("Score (0-100)")
        ax.set_ylabel("Cantidad de leads")
        ax.legend()
        _style_ax(ax)
    elif report.chart_kind == "churn_pred":
        x = np.linspace(0, 1, 100)
        y = 1 - (1 - x) ** 2.4
        ax.plot(x, y, color="#C00000", linewidth=2.3, label="Modelo IA (AUC ejemplo: 0.84)")
        ax.plot([0, 1], [0, 1], linestyle="--", color="#888888", label="Azar")
        ax.set_title("Curva ROC de predicción de abandono")
        ax.set_xlabel("FPR")
        ax.set_ylabel("TPR")
        ax.legend(loc="lower right")
        _style_ax(ax)
    else:
        ax.text(0.5, 0.5, "Sin visual", ha="center", va="center")

    fig.tight_layout()
    fig.savefig(output_path, bbox_inches="tight")
    plt.close(fig)


def build_pdf(output_pdf: Path, charts_dir: Path) -> None:
    charts_dir.mkdir(parents=True, exist_ok=True)

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleCustom",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=19,
        leading=23,
        textColor=colors.HexColor("#1F2937"),
        spaceAfter=14,
    )
    h2 = ParagraphStyle(
        "Heading2Custom",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=17,
        textColor=colors.HexColor("#0F4C81"),
        spaceAfter=8,
    )
    body = ParagraphStyle(
        "BodyCustom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.6,
        leading=13.4,
        spaceAfter=5,
    )
    small = ParagraphStyle(
        "SmallCustom",
        parent=styles["BodyText"],
        fontName="Helvetica-Oblique",
        fontSize=8.5,
        textColor=colors.HexColor("#4B5563"),
        leading=11.5,
    )

    doc = SimpleDocTemplate(
        str(output_pdf),
        pagesize=A4,
        leftMargin=1.5 * cm,
        rightMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.2 * cm,
        title="Catálogo técnico de reportes para dashboard CRM",
        author="Cursor Cloud Agent",
    )

    story = []
    story.append(Paragraph("Catálogo técnico de reportes para dashboard CRM", title_style))
    story.append(
        Paragraph(
            "Documento para desarrolladores y diseñadores. Incluye ejemplos visuales, "
            "origen de datos, lógica de cálculo y lineamientos de UX para widgets "
            "arrastrables (drag-and-drop) en dashboards personalizados.",
            body,
        )
    )
    story.append(Spacer(1, 8))

    resumen_tabla = Table(
        [
            ["Fase", "Cantidad", "Objetivo principal"],
            ["Fase 1", "6", "Visibilidad operativa y control diario"],
            ["Fase 2", "5", "Optimización de adquisición y conversión"],
            ["Fase 3", "4", "Analítica avanzada y modelos predictivos"],
            ["Total", "15", "Roadmap completo de reporting"],
        ],
        colWidths=[3.1 * cm, 2.3 * cm, 11.7 * cm],
    )
    resumen_tabla.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F8FAFC")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]
        )
    )
    story.append(resumen_tabla)
    story.append(Spacer(1, 10))
    story.append(
        Paragraph(
            "<b>Requerimiento transversal: dashboard customizado drag-and-drop</b><br/>"
            "Cada reporte debe implementarse como widget independiente (metadatos + layout), "
            "con soporte de mover, redimensionar, guardar plantilla por usuario y "
            "restaurar diseño predeterminado por rol.",
            body,
        )
    )
    story.append(
        Paragraph(
            "Sugerencia técnica de layout: grid de 12 columnas, alturas por múltiplos de 80 px, "
            "persistencia en tabla <i>dashboard_layouts</i> (user_id, widget_id, x, y, w, h, filtros_json, versión).",
            small,
        )
    )
    story.append(PageBreak())

    for idx, rep in enumerate(REPORTES, start=1):
        chart_path = charts_dir / f"reporte_{idx:02d}.png"
        create_chart(rep, chart_path, seed=100 + idx)

        story.append(Paragraph(f"{idx}. {rep.titulo}", h2))
        story.append(Paragraph(f"<b>{rep.fase}</b>", small))
        story.append(Spacer(1, 4))

        info_table = Table(
            [
                ["Objetivo", rep.objetivo],
                ["Fuente de datos", rep.fuente_datos],
                ["Lógica de cálculo", rep.logica],
                ["Idea visual en dashboard", rep.idea_widget],
                ["Cómo leer el gráfico", rep.lectura],
            ],
            colWidths=[4.2 * cm, 13.3 * cm],
        )
        info_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#E2E8F0")),
                    ("BACKGROUND", (1, 0), (1, -1), colors.HexColor("#FFFFFF")),
                    ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#0F172A")),
                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                    ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
                    ("FONTSIZE", (0, 0), (-1, -1), 9),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        story.append(info_table)
        story.append(Spacer(1, 7))

        story.append(Image(str(chart_path), width=17.2 * cm, height=8.3 * cm))
        story.append(Spacer(1, 6))
        story.append(
            Paragraph(
                "Notas de implementación: instrumentar filtros compartidos "
                "(rango temporal, owner, segmento) y eventos de interacción "
                "del widget (drag-start, drop, resize, filter-change) para analítica de uso.",
                small,
            )
        )

        if idx < len(REPORTES):
            story.append(PageBreak())

    doc.build(story)


def main() -> None:
    out_dir = Path("docs")
    out_dir.mkdir(exist_ok=True)
    charts_dir = out_dir / "tmp_charts"
    output_pdf = out_dir / "reportes_dashboard_tecnico.pdf"
    build_pdf(output_pdf=output_pdf, charts_dir=charts_dir)
    print(f"PDF generado en: {output_pdf.resolve()}")


if __name__ == "__main__":
    main()
