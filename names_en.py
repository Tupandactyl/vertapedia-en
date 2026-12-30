"""나라·지역 이름(영어). ISO 코드 이름은 iso_en.json(브라우저 Intl.DisplayNames)에서 받고, 나눈 지역은 여기서 정한다."""
import json
from pathlib import Path

ISO = json.loads((Path(__file__).parent / "iso_en.json").read_text(encoding="utf-8"))
ISO = {k: v.replace(" & ", " and ").replace("St. ", "Saint ") for k, v in ISO.items()}
ISO.update(FK="Falkland Islands", MM="Myanmar", CD="DR Congo", CG="Republic of the Congo", VC="Saint Vincent and the Grenadines",
           TC="Turks and Caicos Islands", BL="Saint Barthélemy", UM="U.S. Outlying Islands")
SUBREGION = {
    "AR-S": "Patagonia (Argentina)", "AU-TAS": "Tasmania", "BR-C": "Central and northeastern Brazil", "BR-N": "Brazilian Amazon",
    "CA-W": "Western Canada", "CN-NE": "Northeastern China", "CN-W": "Western China", "EC-GAL": "Galápagos Islands", "ES-CN": "Canary Islands",
    "ID-PAP": "Indonesian New Guinea", "ID-WAL": "Wallacea (Indonesia)", "IN-AN": "Andaman and Nicobar Islands", "JP-OKI": "Okinawa",
    "MX-N": "Northern Mexico", "PT-AC": "Azores", "PT-MA": "Madeira", "RU-AS": "Asian Russia", "US-AK": "Alaska", "US-HI": "Hawaii",
    "US-W": "Western United States", "X-CYN": "Northern Cyprus", "X-KAS": "Siachen Glacier", "X-SOL": "Somaliland", "XZ": "High seas"}
# 나눈 나라에서 '본토' 칸만 가리킬 때
MAIN = {"RU": "European Russia", "MX": "Central and southern Mexico", "US": "Eastern United States", "BR": "Southern and southeastern Brazil",
        "ES": "Mainland Spain", "AR": "Northern and central Argentina", "EC": "Mainland Ecuador", "IN": "Mainland India", "ID": "Western Indonesia",
        "JP": "Mainland Japan", "CN": "Central and southern China", "CA": "Eastern and northern Canada", "PT": "Mainland Portugal", "AU": "Mainland Australia"}
SUB = {"동아시아": "East Asia", "동남아시아": "Southeast Asia", "남아시아": "South Asia", "중앙아시아": "Central Asia", "북아시아": "North Asia", "서아시아": "West Asia",
       "북유럽": "Northern Europe", "서유럽": "Western Europe", "남유럽": "Southern Europe", "동유럽": "Eastern Europe", "북아프리카": "North Africa",
       "서아프리카": "West Africa", "중앙아프리카": "Central Africa", "동아프리카": "East Africa", "남아프리카": "Southern Africa", "북아메리카": "North America",
       "중앙아메리카": "Central America", "카리브해": "Caribbean", "남아메리카": "South America", "오스트레일리아·뉴질랜드": "Australia and New Zealand",
       "멜라네시아": "Melanesia", "미크로네시아": "Micronesia", "폴리네시아": "Polynesia", "기타": "Other"}


def page_name(c):
    """지역 페이지 이름(나라 전체)"""
    return SUBREGION.get(c) or ISO.get(c) or c


def dist_name(c):
    """분포 목록의 이름(나눈 나라는 본토 쪽 이름)"""
    return MAIN.get(c) or page_name(c)
