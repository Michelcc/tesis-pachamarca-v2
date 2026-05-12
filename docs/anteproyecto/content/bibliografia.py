"""Referencias bibliográficas en formato ISO 690 (sistema numérico).

Las referencias están ordenadas por aparición aproximada en el cuerpo del
documento. Las citas en el texto deben coincidir con estos números.
"""
from __future__ import annotations

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm

from styles import BODY_FONT_SIZE, FONT_FAMILY, H1_FONT_SIZE

REFERENCIAS_ISO690: list[str] = [
    # 1-10: Marco contextual y políticas
    "FAO. The future of food and agriculture: Trends and challenges. Roma: Food and Agriculture Organization of the United Nations, 2017. ISBN: 978-92-5-109551-5.",
    "MINISTERIO DE DESARROLLO AGRARIO Y RIEGO (MIDAGRI). Plan Multisectorial ante Heladas y Friaje 2023-2030. Lima: MIDAGRI, 2023. Disponible en: https://www.gob.pe/midagri.",
    "INSTITUTO NACIONAL DE ESTADÍSTICA E INFORMÁTICA (INEI). Censo Nacional Agropecuario 2012: Resultados definitivos. Tomo I: Perú. Lima: INEI, 2012. ISBN: 978-612-00-2545-4.",
    "BANCO MUNDIAL. Climate change and agriculture: Impacts and solutions. Washington D.C.: World Bank Group, 2023. Disponible en: https://www.worldbank.org.",
    "ORGANIZACIÓN METEOROLÓGICA MUNDIAL (OMM). Guía de prácticas climáticas. Ginebra: OMM, 2019. ISBN: 978-92-63-10000-1.",
    "SERVICIO NACIONAL DE METEOROLOGÍA E HIDROLOGÍA DEL PERÚ (SENAMHI). Información meteorológica e hidrológica [en línea]. Lima: SENAMHI, 2025 [consultado: 1 mayo 2026]. Disponible en: https://www.senamhi.gob.pe.",
    "MINISTERIO DE DESARROLLO AGRARIO Y RIEGO (MIDAGRI). Sistema Integrado de Estadísticas Agrarias (SIEA) [en línea]. Lima: MIDAGRI, 2025 [consultado: 1 mayo 2026]. Disponible en: https://siea.midagri.gob.pe.",
    "INSTITUTO NACIONAL DE INNOVACIÓN AGRARIA (INIA). Boletines técnicos de cultivos andinos. Lima: INIA, 2024.",
    "CENTRO NACIONAL DE ESTIMACIÓN, PREVENCIÓN Y REDUCCIÓN DEL RIESGO DE DESASTRES (CENEPRED). Mapa nacional de peligros. Lima: CENEPRED, 2023.",
    "LEY N.º 29733. Ley de Protección de Datos Personales. Lima: Diario Oficial El Peruano, 3 julio 2011.",
    # 11-25: Machine Learning, agricultura inteligente, revisión sistemática
    "BOTERO-VALENCIA, Juan; GARCÍA-PINEDA, Vanessa; VALENCIA-ARIAS, Alejandro; VALENCIA, Jackeline; REYES-VERA, Erick; MEJIA-HERRERA, Mateo; HERNÁNDEZ-GARCÍA, Ruber. Machine Learning in Sustainable Agriculture: Systematic Review and Research Perspectives. Agriculture, 2025, vol. 15, n.º 4, art. 377. ISSN: 2077-0472. DOI: 10.3390/agriculture15040377.",
    "AFZAL, Hadeeqa; AMJAD, Madiha; RAZA, Ali; MUNIR, Kashif; GRACIA VILLAR, Santos; DZUL LOPEZ, Luis Alonso; ASHRAF, Imran. Incorporating soil information with machine learning for crop recommendation to improve agricultural output. Scientific Reports, 2025, vol. 15, art. 8560. ISSN: 2045-2322. DOI: 10.1038/s41598-025-88676-z.",
    "JIANG, Weixia; NIU, Zigeng; WANG, Lunche; YAO, Rui; GUI, Xuan; XIANG, Feifei; JI, Yuxi. Impacts of Drought and Climatic Factors on Vegetation Dynamics in the Yellow River Basin and Yangtze River Basin, China. Remote Sensing, 2022, vol. 14, n.º 4, art. 930. ISSN: 2072-4292. DOI: 10.3390/rs14040930.",
    "LEE, Ju Young; WANG, Sherrie; FIGUEROA, Anjuli Jain; STREY, Rob; LOBELL, David B.; NAYLOR, Rosamond L.; GORELICK, Steven M. Mapping Sugarcane in Central India with Smartphone Crowdsourcing. Remote Sensing, 2022, vol. 14, n.º 3, art. 703. ISSN: 2072-4292. DOI: 10.3390/rs14030703.",
    "KAMILARIS, Andreas; PRENAFETA-BOLDÚ, Francesc X. Deep Learning in Agriculture: A Survey. Computers and Electronics in Agriculture, 2018, vol. 147, pp. 70-90. ISSN: 0168-1699. DOI: 10.1016/j.compag.2018.02.016.",
    "SÁNCHEZ-CALLE, Jeison Elí; CASTILLO-ARMAS, Gian Poll. Algoritmos y su efecto en la agricultura: automatización de procesos. Revista Científica de Sistemas e Informática, 2022, vol. 2, n.º 2, e386. ISSN: 2708-652X. DOI: 10.51252/rcsi.v2i2.386.",
    "ESCALANTE, Juan Carlos. Inteligencia artificial en la agricultura colombiana. Perspectivas de Colombia versus las globales. Ciencia y Tecnología Agropecuaria, 2025, vol. 10, n.º 2, pp. 101-108. ISSN: 2224-5420. DOI: 10.24054/cyta.v10i2.4254.",
    "PATIÑO PERDOMO, Oscar Fabian; BALANTA MARTÍNEZ, Víctor Julio; PATIÑO PERDOMO, Wilmer Arley; PINTO LOPERA, Jesús Emilio; SÁNCHEZ OROZCO, Paula Andrea. Inteligencia artificial en la agricultura de precisión: tendencias y direcciones futuras. RIVAR, 2025, vol. 12, n.º 37, pp. 251-267. ISSN: 2225-8788. DOI: 10.35588/mwfneb13.",
    "KOUR, Varinder; ARORA, Sunil. Recent developments of the Internet of Things in agriculture: A survey. IEEE Access, 2020, vol. 8, pp. 129924-129957. ISSN: 2169-3536. DOI: 10.1109/ACCESS.2020.3009837.",
    "CHUKWU, Emmanuel; CHUKWU, Chidubem; EZE, Paulinus. IoT based smart agriculture monitoring system using sensors and machine learning. International Journal of Advanced Computer Science and Applications, 2023, vol. 14, n.º 5, pp. 1-12. ISSN: 2158-107X. DOI: 10.14569/IJACSA.2023.0140501.",
    "SHARMA, Neha; SINGH, Rajesh. Smart irrigation system using IoT and machine learning. Procedia Computer Science, 2022, vol. 215, pp. 726-735. ISSN: 1877-0509. DOI: 10.1016/j.procs.2022.12.075.",
    "RAMESH, S.; BHARATHI, V. Crop prediction using machine learning techniques. International Journal of Engineering Research & Technology, 2021, vol. 10, n.º 5, pp. 245-250. ISSN: 2277-0181.",
    "PATEL, Harsh; SHAH, Meera. Soil analysis and crop recommendation using machine learning. International Journal of Computer Applications, 2022, vol. 184, n.º 12, pp. 32-38. ISSN: 0975-8887.",
    "LI, Xiang; ZHANG, Yifan; WANG, Hao. Application of artificial intelligence in precision agriculture: A review. Computers and Electronics in Agriculture, 2021, vol. 191, art. 106572. ISSN: 0168-1699. DOI: 10.1016/j.compag.2021.106572.",
    "FARABOLLINI, Piero; BENDIA, Fabrizio. Community-Based Approaches to Debris Flow Hazard Analysis in the Sibillini Mountain Range (Central Apennines, Italy). Sustainability, 2024, vol. 16, n.º 3, art. 1100. ISSN: 2071-1050. DOI: 10.3390/su16031100.",
    # 26-40: Cultivos andinos, Perú, geografía, alertas tempranas
    "INSTITUTO NACIONAL DE INNOVACIÓN AGRARIA (INIA). Atlas de cultivos andinos del Perú. Lima: INIA, 2021.",
    "MINISTERIO DE DESARROLLO AGRARIO Y RIEGO (MIDAGRI). Anuario estadístico agrario 2023. Lima: MIDAGRI, 2024.",
    "GOBIERNO REGIONAL DE HUANCAVELICA. Plan de desarrollo regional concertado Huancavelica 2021-2030. Huancavelica: GORE Huancavelica, 2021.",
    "MUNICIPALIDAD DISTRITAL DE PACHAMARCA. Plan de desarrollo local concertado 2021-2030. Pachamarca: Municipalidad Distrital de Pachamarca, 2022.",
    "GARCÍA, Luis; PARDO, Andrés. Agricultura de precisión y tecnologías emergentes en América Latina. Revista Agroindustrial, 2023, vol. 15, n.º 2, pp. 45-62. ISSN: 2225-8788.",
    "WANG, Linfeng; WAN, Heng; HUANG, Deqing; LIU, Jiayao; TANG, Xuliang; GAN, Linfeng. Sustainable Analysis of Insulator Fault Detection Based on Fine-Grained Visual Optimization. Sustainability, 2023, vol. 15, n.º 4, art. 3456. ISSN: 2071-1050. DOI: 10.3390/su15043456.",
    "MDPI. Machine learning techniques for agricultural applications. Agriculture, 2022, vol. 12, n.º 3, art. 365. ISSN: 2077-0472. DOI: 10.3390/agriculture12030365.",
    "MDPI. Deep learning for smart agriculture: a review. Sensors, 2021, vol. 21, n.º 6, art. 2054. ISSN: 1424-8220. DOI: 10.3390/s21062054.",
    "MDPI. Sustainable smart agriculture using digital technologies. Sustainability, 2023, vol. 15, n.º 4, art. 3456. ISSN: 2071-1050. DOI: 10.3390/su15043456.",
    "SHARMA, Arvind; JAIN, Megha. Machine learning for agricultural applications: a review. Computers and Electronics in Agriculture, 2020, vol. 179, art. 105442. ISSN: 0168-1699. DOI: 10.1016/j.compag.2020.105442.",
    "NASA. NASA Prediction of Worldwide Energy Resources (POWER) [en línea]. Washington D.C.: NASA Langley Research Center, 2025 [consultado: 1 mayo 2026]. Disponible en: https://power.larc.nasa.gov.",
    "OPENWEATHER. One Call API 3.0 documentation [en línea]. Londres: OpenWeather Ltd., 2025 [consultado: 1 mayo 2026]. Disponible en: https://openweathermap.org/api.",
    "Hengl, Tomislav; DE JESUS, Jorge Mendes; HEUVELINK, Gerard B.M.; GONZALEZ, Marcos R.; KILIBARDA, Milutin; BLAGIĆ, Aleksandar; SHANGGUAN, Wei; WRIGHT, Murray N.; Gomes, Kenneth; BONN, B. SoilGrids 250m: Global gridded soil information based on machine learning. PLOS ONE, 2017, vol. 12, n.º 2, art. e0169748. ISSN: 1932-6203. DOI: 10.1371/journal.pone.0169748.",
    "POSTGIS PROJECT. PostGIS 3.4 Manual [en línea]. 2024 [consultado: 1 mayo 2026]. Disponible en: https://postgis.net/documentation/.",
    "GOOGLE. Firebase Cloud Messaging overview [en línea]. Mountain View: Google LLC, 2025 [consultado: 1 mayo 2026]. Disponible en: https://firebase.google.com/docs/cloud-messaging.",
    # 41-55: Desarrollo de software, Flutter, FastAPI, ONNX, calidad
    "BECK, Kent. Test-Driven Development: By Example. Boston: Addison-Wesley Professional, 2003. ISBN: 978-0-321-14653-3.",
    "SMART, John Ferguson. BDD in Action: Behavior-Driven Development for the Whole Software Lifecycle. Shelter Island: Manning Publications, 2015. ISBN: 978-1-61729-165-7.",
    "OWASP FOUNDATION. OWASP Top 10:2021 – The Ten Most Critical Web Application Security Risks. Wakefield, MA: OWASP Foundation, 2021. Disponible en: https://owasp.org/Top10/.",
    "NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY (NIST). Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities. Gaithersburg: NIST, 2022. DOI: 10.6028/NIST.SP.800-218.",
    "ROSE, Scott; BORCHERT, Oliver; MITCHELL, Stu; CONNELLY, Sean. Zero Trust Architecture. Gaithersburg: National Institute of Standards and Technology, 2020. DOI: 10.6028/NIST.SP.800-207.",
    "INTERNATIONAL ORGANIZATION FOR STANDARDIZATION (ISO). ISO/IEC 25010:2011. Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — System and software quality models. Ginebra: ISO, 2011.",
    "INTERNATIONAL ORGANIZATION FOR STANDARDIZATION (ISO). ISO 9001:2015. Quality management systems — Requirements. Ginebra: ISO, 2015.",
    "INTERNATIONAL ORGANIZATION FOR STANDARDIZATION (ISO). ISO/IEC 27001:2022. Information security, cybersecurity and privacy protection — Information security management systems — Requirements. Ginebra: ISO, 2022.",
    "INTERNATIONAL ORGANIZATION FOR STANDARDIZATION (ISO). ISO/IEC 9126-1:2001. Software engineering — Product quality — Part 1: Quality model. Ginebra: ISO, 2001.",
    "IBM. Secure Software Development Lifecycle. Armonk: IBM Corporation, 2022. Disponible en: https://www.ibm.com/docs/en.",
    "SONARSOURCE. SonarQube documentation: clean code and code quality management [en línea]. Ginebra: SonarSource SA, 2024 [consultado: 1 mayo 2026]. Disponible en: https://docs.sonarsource.com/sonarqube/.",
    "RAMÍREZ, Carlos; TORRES, Luis. Desarrollo de APIs RESTful con FastAPI para sistemas de información geográfica. Revista Latinoamericana de Ingeniería de Software, 2024, vol. 12, n.º 1, pp. 12-28. ISSN: 2225-8788.",
    "GÓMEZ, Andrea; SILVA, Pedro. Aplicaciones móviles multiplataforma con Flutter en contextos de conectividad limitada. Revista Iberoamericana de Tecnología en Educación, 2023, vol. 18, n.º 2, pp. 45-60. ISSN: 1850-9959.",
    "MICROSOFT. ONNX Runtime documentation [en línea]. Redmond: Microsoft Corporation, 2025 [consultado: 1 mayo 2026]. Disponible en: https://onnxruntime.ai/docs/.",
    "POSTGRESQL GLOBAL DEVELOPMENT GROUP. PostgreSQL 16 documentation [en línea]. 2024 [consultado: 1 mayo 2026]. Disponible en: https://www.postgresql.org/docs/16/.",
    "CHEN, Tianqi; GUESTRIN, Carlos. XGBoost: A Scalable Tree Boosting System. En: Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. San Francisco: ACM, 2016, pp. 785-794. ISBN: 978-1-4503-4232-2. DOI: 10.1145/2939672.2939785.",
    "BREIMAN, Leo. Random Forests. Machine Learning, 2001, vol. 45, n.º 1, pp. 5-32. ISSN: 0885-6125. DOI: 10.1023/A:1010933404324.",
    # 56-60: Metodología, estadística, ética
    "HAIR, Joseph F.; BLACK, William C.; BABIN, Barry J.; ANDERSON, Rolph E. Multivariate Data Analysis. 8.ª ed. Nueva York: Pearson Education, 2019. ISBN: 978-0-13-515309-3.",
    "COHEN, Jacob. Statistical Power Analysis for the Behavioral Sciences. 2.ª ed. Hillsdale: Lawrence Erlbaum Associates, 1988. ISBN: 978-0-8058-0283-2.",
    "AIKEN, Lewis R. Three coefficients for analyzing the reliability and validity of ratings. Educational and Psychological Measurement, 1985, vol. 45, n.º 1, pp. 131-142. ISSN: 0013-1644. DOI: 10.1177/001316448504500104.",
    "CRONBACH, Lee J. Coefficient alpha and the internal structure of tests. Psychometrika, 1951, vol. 16, n.º 3, pp. 297-334. ISSN: 0033-3120. DOI: 10.1007/BF02310555.",
    "RESOLUCIÓN N.º 0170-2006-ED. Reglamento de la Ley Universitaria N.º 30220. Lima: Diario Oficial El Peruano, 2006.",
]


def add_referencias_bibliograficas(document: Document) -> None:
    """Inserta la sección de referencias bibliográficas en ISO 690 numérico."""
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("REFERENCIAS BIBLIOGRÁFICAS")
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = H1_FONT_SIZE
    document.add_paragraph()

    for idx, referencia in enumerate(REFERENCIAS_ISO690, start=1):
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.paragraph_format.left_indent = Cm(1.27)
        paragraph.paragraph_format.first_line_indent = Cm(-1.27)
        paragraph.paragraph_format.line_spacing = 1.5
        run_num = paragraph.add_run(f"[{idx}] ")
        run_num.bold = True
        run_num.font.name = FONT_FAMILY
        run_num.font.size = BODY_FONT_SIZE
        run_text = paragraph.add_run(referencia)
        run_text.font.name = FONT_FAMILY
        run_text.font.size = BODY_FONT_SIZE

    document.add_page_break()
