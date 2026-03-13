from staticmap import StaticMap, CircleMarker, Line

coords = {
    "Haneda": (139.7798, 35.5494),
    "Shinjuku": (139.7005, 35.6896),
    "Harajuku": (139.7024, 35.6711),
    "Shibuya": (139.7016, 35.6580),
    "Disneyland": (139.8804, 35.6329),
    "Ghibli": (139.5704, 35.6698),
    "Akihabara": (139.7731, 35.6983),
    "Asakusa": (139.7967, 35.7147),
    "TeamLab": (139.7891, 35.6567),
    "Hakone": (139.0435, 35.2405) # Gora
}

def create_overall_map():
    m = StaticMap(800, 600, url_template='http://a.tile.osm.org/{z}/{x}/{y}.png')
    
    # Add markers
    for name, c in coords.items():
        if name != "Hakone":
            m.add_marker(CircleMarker(c, 'red', 10))
            
    # Draw simple routing lines (Day 3 & Day 4 for example)
    m.add_line(Line([coords["Shinjuku"], coords["Ghibli"]], 'blue', 3))
    m.add_line(Line([coords["Shinjuku"], coords["Akihabara"]], 'green', 3))
    m.add_line(Line([coords["Shinjuku"], coords["Disneyland"]], 'orange', 3))
    
    img = m.render()
    img.save('map_tokyo.png')

def create_hakone_map():
    m = StaticMap(800, 600, url_template='http://a.tile.osm.org/{z}/{x}/{y}.png')
    m.add_marker(CircleMarker(coords["Shinjuku"], 'red', 12))
    m.add_marker(CircleMarker(coords["Hakone"], 'green', 12))
    m.add_line(Line([coords["Shinjuku"], coords["Hakone"]], 'purple', 4))
    
    img = m.render()
    img.save('map_hakone.png')

if __name__ == "__main__":
    create_overall_map()
    create_hakone_map()
    print("Maps generated.")
