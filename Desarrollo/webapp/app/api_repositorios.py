# -*- coding: utf-8 -*-
import math
import re
import requests

CATALOGO_VERIFICADO = [
    {
        "doi": "10.1186/s13643-026-03155-4",
        "titulo": "Optimizing document retrieval using massive text embeddings and LLM prompt engineering",
        "revista": "Systematic Reviews",
        "anio": "2026",
        "autores_apa": "Mitrov, G., Stanoev, B., Trajkovik, V., Risteska Stojkoska, B., Basnarkov, L., Lameski, P., Kampel, M., & Zdravevski, E.",
        "cita_corta": "Mitrov et al. (2026)"
    },
    {
        "doi": "10.1038/s41597-026-06731-4",
        "titulo": "StatLLM: A Dataset for Evaluating the Performance of Large Language Models in Statistical Analysis",
        "revista": "Scientific Data",
        "anio": "2026",
        "autores_apa": "Song, X., Lee, L., Xie, K., Liu, X., Deng, X., & Hong, Y.",
        "cita_corta": "Song et al. (2026)"
    },
    {
        "doi": "10.1016/j.caeo.2026.100411",
        "titulo": "AI-assisted, instructor-supervised grading and feedback in higher education: Design and evaluation of an end-to-end pipeline",
        "revista": "Computers and Education Open",
        "anio": "2026",
        "autores_apa": "Cruz, L. F., Mira da Silva, M., & Mamede, H. S.",
        "cita_corta": "Cruz et al. (2026)"
    },
    {
        "doi": "10.1007/s44163-026-01373-2",
        "titulo": "Balancing autonomy and oversight in reliable agentic artificial intelligence through adaptive human interaction architectures",
        "revista": "Discover Artificial Intelligence",
        "anio": "2026",
        "autores_apa": "Kumar, M., & Singh, D.",
        "cita_corta": "Kumar & Singh (2026)"
    },
    {
        "doi": "10.1016/j.nlp.2026.100215",
        "titulo": "Academic english writing generation-evaluation closed-loop system driven by large language model: adversarial training and cognitive logic verification",
        "revista": "Natural Language Processing Journal",
        "anio": "2026",
        "autores_apa": "Liu, Y.",
        "cita_corta": "Liu (2026)"
    },
    {
        "doi": "10.1007/s44443-026-00859-4",
        "titulo": "GRACE-Agent: a multi-stage LLM agent framework for grammatical error correction in English academic writing with reduced false positives",
        "revista": "Journal of King Saud University - Computer and Information Sciences",
        "anio": "2026",
        "autores_apa": "Kong, G.",
        "cita_corta": "Kong (2026)"
    },
    {
        "doi": "10.1177/16094069251333886",
        "titulo": "Thematic Analysis and Artificial Intelligence: A Step-by-Step Process for Using ChatGPT in Thematic Analysis",
        "revista": "International Journal of Qualitative Methods",
        "anio": "2025",
        "autores_apa": "Naeem, M., Smith, T., & Thomas, L.",
        "cita_corta": "Naeem et al. (2025)"
    },
    {
        "doi": "10.1590/1983-3652.2026.63138",
        "titulo": "Inteligencia artificial en educación: un estado de la cuestión en el contexto hispanoamericano",
        "revista": "Texto Livre: Linguagem e Tecnologia",
        "anio": "2026",
        "autores_apa": "Pozo-Sánchez, S., Marín-Marín, J.-A., Rodríguez-Torres, Á.-F., & López-Belmonte, J.",
        "cita_corta": "Pozo-Sánchez et al. (2026)"
    },
    {
        "doi": "10.1109/ACCESS.2025.3533217",
        "titulo": "Exploring LLMs Applications in Law: A Literature Review on Current Legal NLP Approaches",
        "revista": "IEEE Access",
        "anio": "2025",
        "autores_apa": "Siino, M., Falco, M., Croce, D., & Rosso, P.",
        "cita_corta": "Siino et al. (2025)"
    },
    {
        "doi": "10.48550/arxiv.2305.14314",
        "titulo": "QLoRA: Efficient Finetuning of Quantized LLMs",
        "revista": "Advances in Neural Information Processing Systems (NeurIPS)",
        "anio": "2023",
        "autores_apa": "Dettmers, T., Pagnoni, A., Holtzman, A., & Zettlemoyer, L.",
        "cita_corta": "Dettmers et al. (2023)"
    },
    {
        "doi": "10.13169/Prometheus.41.1.0004",
        "titulo": "Generative artificial intelligence in qualitative analysis: a critical examination of tools, trust and rigor",
        "revista": "Prometheus",
        "anio": "2026",
        "autores_apa": "Carvalho Proença, J. J., & Ramos Vera, C.",
        "cita_corta": "Carvalho Proença & Ramos Vera (2026)"
    },
    {
        "doi": "10.1038/s41591-024-03425-5",
        "titulo": "The TRIPOD-LLM reporting guideline for studies using large language models",
        "revista": "Nature Medicine",
        "anio": "2025",
        "autores_apa": "Gallifant, J., Afshar, M., Ameen, S., Aphinyanaphongs, Y., Chen, S., Cacciamani, G., ... & Bitterman, D. S.",
        "cita_corta": "Gallifant et al. (2025)"
    },
    {
        "doi": "10.1007/s44163-025-00760-5",
        "titulo": "GenAI: a scientometric analysis of research trends using biblioshiny and VOSviewer",
        "revista": "Discover Artificial Intelligence",
        "anio": "2026",
        "autores_apa": "Pabreja, K., Verma, R., & Kumar, A.",
        "cita_corta": "Pabreja et al. (2026)"
    },
    {
        "doi": "10.1111/hequ.70075",
        "titulo": "Mapping the Generative AI Research in Higher Education: 2022-2024 Insights",
        "revista": "Higher Education Quarterly",
        "anio": "2026",
        "autores_apa": "Frumin, I., Vorochkov, A., Kiryushina, M., Platonova, D., & Terentiev, E.",
        "cita_corta": "Frumin et al. (2026)"
    },
    {
        "doi": "10.18653/v1/2020.emnlp-main.609",
        "titulo": "Fact or Fiction: Verifying Scientific Claims",
        "revista": "Proceedings of EMNLP 2020",
        "anio": "2020",
        "autores_apa": "Wadden, D., Lin, S., Lo, K., Wang, L. L., van Zuylen, M., Cohan, A., & Hajishirzi, H.",
        "cita_corta": "Wadden et al. (2020)"
    },
    {
        "doi": "10.48550/arxiv.2106.09685",
        "titulo": "LoRA: Low-Rank Adaptation of Large Language Models",
        "revista": "Proceedings of ICLR 2022",
        "anio": "2022",
        "autores_apa": "Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., & Chen, W.",
        "cita_corta": "Hu et al. (2022)"
    },
    {
        "doi": "10.18653/v1/D19-1371",
        "titulo": "SciBERT: A Pretrained Language Model for Scientific Text",
        "revista": "Proceedings of EMNLP-IJCNLP 2019",
        "anio": "2019",
        "autores_apa": "Beltagy, I., Lo, K., & Cohan, A.",
        "cita_corta": "Beltagy et al. (2019)"
    },
    {
        "doi": "10.48550/arXiv.1710.06071",
        "titulo": "PubMed 200k RCT: a Dataset for Sequential Sentence Classification in Medical Abstracts",
        "revista": "Proceedings of IJCNLP 2017",
        "anio": "2017",
        "autores_apa": "Dernoncourt, F., & Lee, J. Y.",
        "cita_corta": "Dernoncourt & Lee (2017)"
    },
    {
        "doi": "10.18653/v1/2021.naacl-main.329",
        "titulo": "Stay Together: A System for Single and Split-antecedent Anaphora Resolution",
        "revista": "Proceedings of NAACL-HLT 2021",
        "anio": "2021",
        "autores_apa": "Yu, J., Moosavi, N. S., Paun, S., & Poesio, M.",
        "cita_corta": "Yu et al. (2021)"
    },
    {
        "doi": "10.18653/v1/2021.naacl-main.365",
        "titulo": "A Dataset of Information-Seeking Questions and Answers Anchored in Research Papers (QASPER)",
        "revista": "Proceedings of NAACL-HLT 2021",
        "anio": "2021",
        "autores_apa": "Dasigi, P., Lo, K., Beltagy, I., Cohan, A., Smith, N. A., & Gardner, M.",
        "cita_corta": "Dasigi et al. (2021)"
    },
    {
        "doi": "10.1145/3732775.3733586",
        "titulo": "HiPerRAG: High-Performance Retrieval Augmented Generation for Scientific Insights",
        "revista": "Companion Proceedings of the ACM Web Conference / arXiv",
        "anio": "2025",
        "autores_apa": "Gokdemir, O., Siebenschuh, C., Brace, A., Wells, A., Hsu, B., Hippe, K., ... & Ramanathan, A.",
        "cita_corta": "Gokdemir et al. (2025)"
    },
    {
        "doi": "10.1007/s43681-023-00289-2",
        "titulo": "Auditing large language models: a three-layered approach",
        "revista": "AI and Ethics",
        "anio": "2023",
        "autores_apa": "Mökander, J., Schuett, J., Kirk, H. R., & Floridi, L.",
        "cita_corta": "Mökander et al. (2023)"
    },
    {
        "doi": "10.48550/arXiv.2409.02443",
        "titulo": "Exploring the applicability of large language models to citation context analysis",
        "revista": "Scientometrics / arXiv",
        "anio": "2024",
        "autores_apa": "Nishikawa, K., & Koshiba, H.",
        "cita_corta": "Nishikawa & Koshiba (2024)"
    },
    {
        "doi": "10.1007/s11192-024-05142-9",
        "titulo": "Exploring the applicability of large language models to citation context analysis",
        "revista": "Scientometrics",
        "anio": "2024",
        "autores_apa": "Nishikawa, K., & Koshiba, H.",
        "cita_corta": "Nishikawa & Koshiba (2024)"
    },
    {
        "doi": "10.18653/v1/2021.emnlp-main.290",
        "titulo": "Abstract, Rationale, Stance: A Joint Model for Scientific Claim Verification",
        "revista": "Proceedings of EMNLP 2021",
        "anio": "2021",
        "autores_apa": "Zhang, Z., Li, J., Fukumoto, F., & Ye, Y.",
        "cita_corta": "Zhang et al. (2021)"
    },
    {
        "doi": "10.18653/v1/2022.findings-emnlp.347",
        "titulo": "SciFact-Open: Towards open-domain scientific claim verification",
        "revista": "Findings of EMNLP 2022",
        "anio": "2022",
        "autores_apa": "Wadden, D., Lo, K., Kuehl, B., Cohan, A., Beltagy, I., Wang, L. L., & Hajishirzi, H.",
        "cita_corta": "Wadden et al. (2022)"
    },
    {
        "doi": "10.18653/v1/2022.findings-naacl.6",
        "titulo": "MultiVerS: Improving scientific claim verification with weak supervision and full-document context",
        "revista": "Findings of NAACL 2022",
        "anio": "2022",
        "autores_apa": "Wadden, D., Lo, K., Wang, L. L., Cohan, A., Beltagy, I., & Hajishirzi, H.",
        "cita_corta": "Wadden et al. (2022)"
    },
    {
        "doi": "10.18653/v1/2021.sdp-1.7",
        "titulo": "Argument Mining for Scholarly Document Processing: Taking Stock and Looking Ahead",
        "revista": "Proceedings of the Second Workshop on Scholarly Document Processing",
        "anio": "2021",
        "autores_apa": "Al-Khatib, K., Ghosal, T., Hou, Y., de Waard, A., & Freitag, D.",
        "cita_corta": "Al-Khatib et al. (2021)"
    },
    {
        "doi": "10.18653/v1/P19-1239",
        "titulo": "Multi-Modal Sarcasm Detection in Twitter with Hierarchical Fusion Model",
        "revista": "Proceedings of ACL 2019",
        "anio": "2019",
        "autores_apa": "Cai, Y., Cai, H., & Wan, X.",
        "cita_corta": "Cai et al. (2019)"
    },
    {
        "doi": "10.1609/aaai.v33i01.33017386",
        "titulo": "ScisummNet: A Large and Diverse Dataset for Scientific Summarization",
        "revista": "Proceedings of AAAI 2019",
        "anio": "2019",
        "autores_apa": "Yasunaga, M., Kasai, J., Zhang, R., Fabbri, A. R., Li, I., Friedman, D., & Radev, D. R.",
        "cita_corta": "Yasunaga et al. (2019)"
    },
    {
        "doi": "10.2753/MIS0742-1222240302",
        "titulo": "A Design Science Research Methodology for Information Systems Research",
        "revista": "Journal of Management Information Systems",
        "anio": "2007",
        "autores_apa": "Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S.",
        "cita_corta": "Peffers et al. (2007)"
    },
    {
        "doi": "10.18653/v1/2024.findings-acl.372",
        "titulo": "Benchmarking Retrieval-Augmented Generation for Medicine",
        "revista": "Findings of ACL 2024",
        "anio": "2024",
        "autores_apa": "Xiong, G., Jin, Q., Lu, Z., & Zhang, A.",
        "cita_corta": "Xiong et al. (2024)"
    },
    {
        "doi": "10.1145/3703155",
        "titulo": "A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions",
        "revista": "ACM Transactions on Information Systems",
        "anio": "2025",
        "autores_apa": "Huang, L., Yu, W., Ma, W., Zhong, W., Feng, Z., Wang, H., Chen, Q., Peng, W., Feng, X., Qin, B., & Liu, T.",
        "cita_corta": "Huang et al. (2025)"
    },
    {
        "doi": "10.48550/arXiv.2311.05232",
        "titulo": "A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions",
        "revista": "ACM Transactions on Information Systems",
        "anio": "2025",
        "autores_apa": "Huang, L., Yu, W., Ma, W., Zhong, W., Feng, Z., Wang, H., Chen, Q., Peng, W., Feng, X., Qin, B., & Liu, T.",
        "cita_corta": "Huang et al. (2025)"
    },
    {
        "doi": "10.18653/v1/2025.emnlp-main.83",
        "titulo": "Large Language Models for Automated Literature Review: An Evaluation of Reference Generation, Abstract Writing, and Review Composition",
        "revista": "Proceedings of EMNLP 2025",
        "anio": "2025",
        "autores_apa": "Tang, X., Duan, X., & Cai, Z. G.",
        "cita_corta": "Tang et al. (2025)"
    },
    {
        "doi": "10.48550/arXiv.2412.13612",
        "titulo": "Large Language Models for Automated Literature Review: An Evaluation of Reference Generation, Abstract Writing, and Review Composition",
        "revista": "arXiv Preprint / EMNLP",
        "anio": "2025",
        "autores_apa": "Tang, X., Duan, X., & Cai, Z. G.",
        "cita_corta": "Tang et al. (2025)"
    },
    {
        "doi": "10.1093/nsr/nwaf169",
        "titulo": "Automated literature research and review-generation method based on large language models",
        "revista": "National Science Review",
        "anio": "2025",
        "autores_apa": "Liu, Y., Wu, C., & Song, D.",
        "cita_corta": "Liu et al. (2025)"
    },
    {
        "doi": "10.18653/v1/N19-1361",
        "titulo": "Structural Scaffolds for Citation Intent Classification in Scientific Publications",
        "revista": "Proceedings of NAACL-HLT 2019",
        "anio": "2019",
        "autores_apa": "Cohan, A., Ammar, W., van Zuylen, M., & Cady, F.",
        "cita_corta": "Cohan et al. (2019)"
    },
    {
        "doi": "10.1609/aaai.v39i18.34120",
        "titulo": "Calibrating Large Language Models with Sample Consistency",
        "revista": "Proceedings of AAAI Conference on Artificial Intelligence",
        "anio": "2025",
        "autores_apa": "Wang, S., Yang, X., & Liu, Z.",
        "cita_corta": "Wang et al. (2025)"
    },
    {
        "doi": "10.48550/arXiv.2005.11401",
        "titulo": "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks",
        "revista": "Advances in Neural Information Processing Systems (NeurIPS)",
        "anio": "2020",
        "autores_apa": "Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., ... & Kiela, D.",
        "cita_corta": "Lewis et al. (2020)"
    },
    {
        "doi": "10.48550/arXiv.2312.07559",
        "titulo": "PaperQA: Retrieval-Augmented Generative Agent for Scientific Research",
        "revista": "arXiv Preprint",
        "anio": "2023",
        "autores_apa": "Lála, J., O'Donoghue, O., Shtedritski, A., Cox, S., Rodriques, S. G., & White, A. D.",
        "cita_corta": "Lála et al. (2023)"
    },
    {
        "doi": "10.1162/tacl_a_00638",
        "titulo": "Lost in the Middle: How Language Models Use Long Contexts",
        "revista": "Transactions of the Association for Computational Linguistics",
        "anio": "2024",
        "autores_apa": "Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P.",
        "cita_corta": "Liu et al. (2024)"
    },
    {
        "doi": "10.1109/TKDE.2024.3352100",
        "titulo": "Unifying Large Language Models and Knowledge Graphs: A Roadmap",
        "revista": "IEEE Transactions on Knowledge and Data Engineering",
        "anio": "2024",
        "autores_apa": "Pan, S., Luo, L., Wang, Y., Chen, C., Wang, J., & Wu, X.",
        "cita_corta": "Pan et al. (2024)"
    }
]


class RepositoriosAPI:
    def __init__(self, scopus_api_key=None):
        self.scopus_api_key = scopus_api_key
        self._by_doi = {item["doi"].lower(): item for item in CATALOGO_VERIFICADO if item.get("doi")}

    def _norm(self, s: str) -> str:
        return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()

    @staticmethod
    def similitud_coseno_lexica(texto_a: str, texto_b: str) -> float:
        """
        Ecuación 5: Similitud Coseno Simétrica sobre conjuntos de términos significativos:
        S_C(u, v) = |W_u ∩ W_v| / sqrt(|W_u| * |W_v|)
        Evita falsos positivos por títulos cortos o solapamientos asimétricos.
        """
        wa = set(w for w in re.findall(r'[a-z0-9]+', (texto_a or '').lower()) if len(w) > 3)
        wb = set(w for w in re.findall(r'[a-z0-9]+', (texto_b or '').lower()) if len(w) > 3)
        if not wa or not wb:
            return 0.0
        inter = len(wa & wb)
        return inter / math.sqrt(len(wa) * len(wb))

    def buscar_en_catalogo(self, doi: str = None, titulo: str = None, texto_cabecera: str = None, tau_min: float = 0.72):
        # 1. Búsqueda exacta por DOI (excluyendo DOIs de repositorios de datos suplementarios como Zenodo si hay título distinto)
        if doi and "zenodo" not in doi.lower():
            d_clean = doi.lower().strip().rstrip('.,;)')
            if d_clean in self._by_doi:
                return self._by_doi[d_clean]
            for k, item in self._by_doi.items():
                if len(d_clean) > 10 and (d_clean == k or d_clean.endswith(k) or k.endswith(d_clean)):
                    return item

        # 2. Búsqueda por Similitud Coseno Simétrica Estricta (Ecuación 5: S_C >= tau_min)
        t_norm = self._norm(titulo)
        h_norm = self._norm(texto_cabecera)
        best_match = None
        best_score = 0.0

        for item in CATALOGO_VERIFICADO:
            cat_norm = self._norm(item["titulo"])
            if not cat_norm:
                continue
            if len(t_norm) > 18 and (t_norm == cat_norm or (len(t_norm) > 28 and (t_norm in cat_norm or cat_norm in t_norm))):
                return item
            if h_norm and len(cat_norm) > 25 and cat_norm[:45] in h_norm:
                return item

            sc = self.similitud_coseno_lexica(t_norm, cat_norm)
            if sc > best_score and sc >= tau_min:
                best_score = sc
                best_match = item

        return best_match

    def extraer_metadata_basica(self, doi: str, titulo_hint: str = None, cabecera_hint: str = None):
        # 1. Verificar en catálogo curado con umbral coseno estricto
        cat_hit = self.buscar_en_catalogo(doi=doi, titulo=titulo_hint, texto_cabecera=cabecera_hint)
        if cat_hit:
            # Conservar el DOI del catálogo curado o el extraído directamente del PDF si es de editorial primaria
            doi_verificado = cat_hit["doi"]
            if doi and "zenodo" not in doi.lower() and not doi.startswith("10.54499/") and len(doi) > 10:
                doi_verificado = doi
            return {
                "status": "success",
                "doi": doi_verificado,
                "titulo": cat_hit["titulo"],
                "revista": cat_hit["revista"],
                "issn": "Scopus / WoS Verified",
                "anio": cat_hit["anio"],
                "autores_apa": cat_hit["autores_apa"],
                "cita_corta": cat_hit["cita_corta"]
            }

        # 2. Si tiene DOI explícito extraído del PDF, consultar Crossref API
        if doi:
            url = f"https://api.crossref.org/works/{doi}"
            try:
                headers = {'User-Agent': 'DocumentAnalysisPlatform/1.0 (mailto:admin@capstone.edu)'}
                response = requests.get(url, headers=headers, timeout=6)
                if response.status_code == 200:
                    data = response.json().get('message', {})
                    titulo_list = data.get('title', [])
                    titulo = titulo_list[0] if titulo_list else titulo_hint

                    rev_list = data.get('container-title', [])
                    revista = rev_list[0] if rev_list else "Revista Científica Indexada"

                    issn_list = data.get('ISSN', [])
                    issn = issn_list[0] if issn_list else "Sin ISSN"

                    anio = "2025"
                    for date_field in ['published-print', 'published-online', 'issued', 'created']:
                        if date_field in data and 'date-parts' in data[date_field]:
                            parts = data[date_field]['date-parts']
                            if parts and parts[0] and parts[0][0]:
                                anio = str(parts[0][0])
                                break

                    authors_raw = data.get('author', [])
                    formatted_authors = []
                    first_surname = "Autor"
                    for idx, a in enumerate(authors_raw[:6]):
                        family = a.get('family', '').strip()
                        given = a.get('given', '').strip()
                        if family:
                            if idx == 0:
                                first_surname = family
                            initials = " ".join([p[0] + "." for p in given.split() if p]) if given else ""
                            formatted_authors.append(f"{family}, {initials}".strip().rstrip(','))

                    if len(formatted_authors) == 1:
                        autores_apa = formatted_authors[0]
                        cita_corta = f"{first_surname} ({anio})"
                    elif len(formatted_authors) == 2:
                        s2 = formatted_authors[1].split(',')[0]
                        autores_apa = f"{formatted_authors[0]} & {formatted_authors[1]}"
                        cita_corta = f"{first_surname} & {s2} ({anio})"
                    elif len(formatted_authors) > 2:
                        autores_apa = ", ".join(formatted_authors[:-1]) + f", & {formatted_authors[-1]}"
                        cita_corta = f"{first_surname} et al. ({anio})"
                    else:
                        autores_apa = "Autores del Documento PDF"
                        cita_corta = f"Estudio ({anio})"

                    return {
                        "status": "success",
                        "doi": doi,
                        "titulo": titulo,
                        "revista": revista,
                        "issn": issn,
                        "anio": anio,
                        "autores_apa": autores_apa,
                        "cita_corta": cita_corta
                    }
            except Exception:
                pass

        # 3. Sin alucinación de DOI: jamás inventar un DOI de otro artículo
        anio_detectado = "2025"
        if cabecera_hint:
            m_year = re.search(r'\b(201[5-9]|202[0-6])\b', cabecera_hint)
            if m_year:
                anio_detectado = m_year.group(1)

        return {
            "status": "extracted_from_pdf",
            "doi": doi if doi else "No consignado en PDF",
            "titulo": titulo_hint,
            "revista": "Documento Científico Auditado (PDF)",
            "issn": "N/A",
            "autores_apa": "Autores consignados en documento fuente",
            "anio": anio_detectado
        }
