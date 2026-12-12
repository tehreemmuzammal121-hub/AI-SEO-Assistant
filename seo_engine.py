import os
from typing import Literal, TypeVar
from google import genai
from google.genai import types
from pydantic import BaseModel, Field
import streamlit as st

SchemaT = TypeVar("SchemaT", bound=BaseModel)

FALLBACK_MODELS = [
    "gemini-3.8-flash",
    "gemini-4-hydrogen",
    "gemini-3.5-flash-lite",
]


class KeywordItem(BaseModel):
    keyword: str = Field(description="Target SEO keyword phrase")
    search_intent: Literal["Informational", "Commercial", "Transactional", "Navigational"]
    content_angle: str = Field(description="Short angle for ranking this keyword")


class OutlineSection(BaseModel):
    heading: str = Field(description="H2 or H3 heading")
    key_points: list[str] = Field(description="Main bullet points to cover")


class SeoStrategyReport(BaseModel):
    seo_title: str = Field(description="Compelling SEO title around 50-60 characters")
    meta_description: str = Field(description="Engaging meta description around 140-160 characters")
    keywords: list[KeywordItem] = Field(description="6 to 8 relevant SEO keywords")
    outline: list[OutlineSection] = Field(description="4 to 5 structured content sections")
    faqs: list[str] = Field(description="3 to 4 helpful FAQ questions")


class OnPageAuditReport(BaseModel):
    seo_score: int = Field(description="Score out of 100")
    summary: str = Field(description="Brief overall audit summary")
    strengths: list[str] = Field(description="What is already working well")
    improvements: list[str] = Field(description="Actionable SEO fixes")
    missing_topics: list[str] = Field(description="Important subtopics or keywords to add")


class BacklinkOpportunity(BaseModel):
    tactic: str = Field(description="Link building or digital PR tactic")
    target_sites: str = Field(description="Type of websites or publications to pitch")
    pitch_angle: str = Field(description="Practical outreach or value proposition angle")


class OffPageSeoReport(BaseModel):
    strategy_summary: str = Field(description="Overall off-page and authority building summary")
    backlink_opportunities: list[BacklinkOpportunity] = Field(
        description="5 to 6 practical link building and outreach opportunities"
    )
    anchor_text_guidelines: list[str] = Field(
        description="4 safe anchor text ratio and placement guidelines"
    )
    authority_signals: list[str] = Field(
        description="4 to 5 brand, citation, and local/social authority signals"
    )
    action_checklist: list[str] = Field(
        description="5 step-by-step off-page execution tasks"
    )


class TechnicalSeoReport(BaseModel):
    technical_overview: str = Field(description="Summary of technical SEO priorities for this site")
    crawlability_indexing: list[str] = Field(
        description="4 to 5 robots.txt, XML sitemap, canonical, and URL structure checks"
    )
    speed_core_web_vitals: list[str] = Field(
        description="4 to 5 LCP, INP, CLS, caching, and asset optimization actions"
    )
    schema_mobile_structure: list[str] = Field(
        description="4 to 5 JSON-LD schema, mobile UX, and internal linking recommendations"
    )
    priority_fixes: list[str] = Field(
        description="5 high-impact technical SEO tasks ordered by priority"
    )


def _get_api_key() -> str:
    if "GEMINI_API_KEY" in st.secrets and st.secrets["GEMINI_API_KEY"]:
        return str(st.secrets["GEMINI_API_KEY"]).strip()
    env_key = os.getenv("GEMINI_API_KEY", "").strip()
    if env_key:
        return env_key
    raise ValueError(
        "GEMINI_API_KEY not found. Please add it to .streamlit/secrets.toml or Streamlit Secrets."
    )


def _get_client() -> genai.Client:
    return genai.Client(api_key=_get_api_key())


def _should_try_next_model(exc: Exception) -> bool:
    msg = str(exc).lower()
    return (
        "503" in msg
        or "unavailable" in msg
        or "high demand" in msg
        or "429" in msg
        or "resource_exhausted" in msg
        or "quota" in msg
        or "404" in msg
        or "not_found" in msg
        or "10054" in msg
        or "forcibly closed" in msg
        or "connectionerror" in msg
        or "remotedisconnected" in msg
    )


def _generate_structured_with_fallback(
    prompt: str,
    system_instruction: str,
    response_schema: type[SchemaT],
    temperature: float,
    models: list[str] | None = None,
) -> SchemaT:
    client = _get_client()
    model_list = models or FALLBACK_MODELS
    last_error: Exception | None = None

    for model_name in model_list:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    response_mime_type="application/json",
                    response_schema=response_schema,
                    temperature=temperature,
                ),
            )
            if response.parsed is not None:
                return response.parsed
            return response_schema.model_validate_json(response.text)
        except Exception as exc:
            last_error = exc
            if _should_try_next_model(exc):
                continue
            raise

    if last_error is not None:
        raise last_error
    raise RuntimeError("No Gemini model available for generation.")


def generate_seo_strategy(topic: str, audience: str, region: str) -> SeoStrategyReport:
    prompt = (
        f"Create a practical SEO content strategy for the topic: '{topic}'.\n"
        f"Target audience: {audience or 'General readers'}.\n"
        f"Target region/market: {region or 'Global / English'}.\n"
        "Provide realistic search intents, a clear article outline, meta tags, and FAQs."
    )
    return _generate_structured_with_fallback(
        prompt=prompt,
        system_instruction="You are an experienced technical and content SEO strategist.",
        response_schema=SeoStrategyReport,
        temperature=0.4,
    )


def audit_on_page_content(
    target_keyword: str, title: str, meta_description: str, draft_text: str
) -> OnPageAuditReport:
    prompt = (
        f"Audit this on-page content for target keyword: '{target_keyword}'.\n"
        f"Proposed SEO Title: {title or 'Not provided'}\n"
        f"Proposed Meta Description: {meta_description or 'Not provided'}\n"
        f"Draft Content:\n{draft_text}"
    )
    return _generate_structured_with_fallback(
        prompt=prompt,
        system_instruction="You are a strict, helpful on-page SEO auditor.",
        response_schema=OnPageAuditReport,
        temperature=0.3,
    )


def generate_off_page_strategy(
    niche_or_topic: str, website_type: str, primary_goal: str, region: str
) -> OffPageSeoReport:
    prompt = (
        f"Build a practical, white-hat Off-Page SEO and authority strategy.\n"
        f"Niche / Main Topic: '{niche_or_topic}'\n"
        f"Website Type: {website_type}\n"
        f"Primary Off-Page Goal: {primary_goal}\n"
        f"Target Region / Market: {region or 'Global'}\n"
        "Provide white-hat link building opportunities, safe anchor text guidelines, brand/citation signals, and a clear action checklist."
    )
    return _generate_structured_with_fallback(
        prompt=prompt,
        system_instruction="You are a senior off-page SEO and digital PR strategist focused on sustainable white-hat authority building.",
        response_schema=OffPageSeoReport,
        temperature=0.4,
    )


def generate_technical_seo_plan(
    site_type: str, cms_platform: str, target_url_or_focus: str, primary_concern: str
) -> TechnicalSeoReport:
    prompt = (
        f"Create an actionable Technical SEO audit and optimization checklist.\n"
        f"Website / Business Type: '{site_type}'\n"
        f"CMS / Tech Stack: {cms_platform}\n"
        f"Domain / Page Focus: {target_url_or_focus or 'General site architecture'}\n"
        f"Primary Technical Priority: {primary_concern}\n"
        "Cover crawlability & indexing, Core Web Vitals & speed, schema & mobile structure, and ordered priority fixes."
    )
    return _generate_structured_with_fallback(
        prompt=prompt,
        system_instruction="You are a senior technical SEO architect specializing in crawl optimization, Core Web Vitals, and structured data.",
        response_schema=TechnicalSeoReport,
        temperature=0.3,
    )