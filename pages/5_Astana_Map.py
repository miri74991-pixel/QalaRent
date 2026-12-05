import streamlit as st
import folium
import requests
from streamlit_folium import st_folium

st.set_page_config(
    page_title="Astana Infrastructure | QalaRent",
    page_icon="🗺️",
    layout="wide"
)

st.title("🗺️ Astana Infrastructure Map")
st.write(
    "Explore educational, healthcare, recreational "
    "and public transport facilities in Astana."
)

st.info(
    "Data source: OpenStreetMap contributors. "
    "Coverage and accuracy depend on community mapping."
)

# Categories and OpenStreetMap tags

CATEGORIES = {
    "Schools and kindergartens": {
        "color": "blue",
        "filter": '["amenity"~"^(school|kindergarten)$"]'
    },
    "Hospitals and clinics": {
        "color": "red",
        "filter": '["amenity"~"^(hospital|clinic|doctors)$"]'
    },
    "Universities": {
        "color": "purple",
        "filter": '["amenity"="university"]'
    },
    "Parks": {
        "color": "green",
        "filter": '["leisure"="park"]'
    },
    "Public transport": {
        "color": "orange",
        "filter": '["highway"="bus_stop"]'
    }
}

# Astana approximate bounding box:
# south, west, north, east

BBOX = (51.00, 71.25, 51.30, 71.65)

@st.cache_data(ttl=3600, show_spinner=False)
def get_osm_data():
    query_parts = []

    for item in CATEGORIES.values():
        query_parts.append(
            f'nwr{item["filter"]}'
            f'({BBOX[0]},{BBOX[1]},{BBOX[2]},{BBOX[3]});'
        )

    query = (
        '[out:json][timeout:60];\n'
        '(' + '\n'.join(query_parts) + '\n);\n'
        'out center tags;'
    )

    response = requests.post(
        "https://overpass-api.de/api/interpreter",
        data={"data": query},
        timeout=90,
        headers={"User-Agent": "QalaRent-Educational-Prototype"}
    )

    response.raise_for_status()
    return response.json()


# User interface

selected_categories = st.multiselect(
    "Choose infrastructure categories",
    options=list(CATEGORIES.keys()),
    default=list(CATEGORIES.keys())
)

if st.button("🔄 Refresh infrastructure data"):
    get_osm_data.clear()

with st.spinner("Loading OpenStreetMap data..."):
    try:
        osm_data = get_osm_data()

        # Create map

        city_map = folium.Map(
            location=[51.1282, 71.4304],
            zoom_start=11,
            tiles="OpenStreetMap"
        )

        counts = {name: 0 for name in CATEGORIES}

        for element in osm_data.get("elements", []):
            tags = element.get("tags", {})

            lat = element.get("lat")
            lon = element.get("lon")

            # Ways and relations may provide a center point
            if lat is None or lon is None:
                center = element.get("center", {})
                lat = center.get("lat")
                lon = center.get("lon")

            if lat is None or lon is None:
                continue

            if tags.get("amenity") in ["school", "kindergarten"]:
                category = "Schools and kindergartens"

            elif tags.get("amenity") in ["hospital", "clinic", "doctors"]:
                category = "Hospitals and clinics"

            elif tags.get("amenity") == "university":
                category = "Universities"

            elif tags.get("leisure") == "park":
                category = "Parks"

            elif tags.get("highway") == "bus_stop":
                category = "Public transport"

            else:
                category = None

            for name, settings in CATEGORIES.items():
                filter_text = settings["filter"]

                # Match the category using OSM tags
                if 'amenity' in filter_text:
                    values = filter_text.split('~"')[-1].split('"')[0]
                    if tags.get("amenity") in values.split("|"):
                        category = name
                elif 'amenity"=' in filter_text:
                    value = filter_text.split('="')[-1].split('"')[0]
                    if tags.get("amenity") == value:
                        category = name
                elif 'leisure' in filter_text:
                    if tags.get("leisure") == "park":
                        category = name
                elif 'highway' in filter_text:
                    if tags.get("highway") == "bus_stop":
                        category = name

            if category not in selected_categories:
                continue

            settings = CATEGORIES[category]
            counts[category] += 1

            object_name = tags.get("name", "Name not available")

            folium.Marker(
                location=[lat, lon],
                tooltip=object_name,
                popup=(
                    f"<b>{object_name}</b><br>"
                    f"Category: {category}<br>"
                    f"OpenStreetMap ID: {element['type']}/{element['id']}"
                ),
                icon=folium.Icon(
                    color=settings["color"],
                    icon="info-sign"
                )
            ).add_to(city_map)

        st.subheader("Infrastructure overview")

        columns = st.columns(len(counts))

        for column, (category, count) in zip(columns, counts.items()):
            with column:
                st.metric(category, count)

        st.subheader("Explore Astana")

        st_folium(
            city_map,
            width=None,
            height=600,
            use_container_width=True
        )

        st.caption(
            "Map data © OpenStreetMap contributors. "
            "Available under the Open Database License (ODbL)."
        )

        st.warning(
            "These counts represent mapped OpenStreetMap objects, "
            "not a verified or complete inventory of city facilities. "
            "Some real facilities may be missing or represented by "
            "multiple map objects."
        )

    except requests.exceptions.Timeout:
        st.error(
            "The map data service took too long to respond. "
            "Please try again later."
        )

    except requests.exceptions.RequestException as error:
        st.error(f"Could not load map data: {error}")

    except Exception as error:
        st.error(f"Unexpected error: {error}")