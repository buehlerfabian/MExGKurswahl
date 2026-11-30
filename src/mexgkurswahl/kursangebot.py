from .models import StudentCourse

# Leistungsfächer
LEISTUNGSFAECHER = [
    StudentCourse(f, "AB3", "LF", kurszahl=4, stdzahl=(5, 5, 5, 5))
    for f in ["M", "Bio", "Ch", "Ph", "Inf"]
]
LEISTUNGSFAECHER.extend(
    [
        StudentCourse(f, "AB1", "LF", kurszahl=4, stdzahl=(5, 5, 5, 5))
        for f in ["D", "E", "F", "L", "Mu", "BK"]
    ]
)
LEISTUNGSFAECHER.extend(
    [
        StudentCourse(f, "AB2", "LF", kurszahl=4, stdzahl=(5, 5, 5, 5))
        for f in ["G", "Geo", "Gk", "Rel", "Eth"]
    ]
)
LEISTUNGSFAECHER.append(StudentCourse("Sp", "Sp", "LF", kurszahl=4, stdzahl=(5, 5, 5, 5)))

# Basisfächer
BASISFAECHER = [
    StudentCourse(f, "AB3", "BF", kurszahl=4, stdzahl=(3, 3, 3, 3))
    for f in ["M", "Bio", "Ch", "Ph", "Inf"]
]
BASISFAECHER.extend(
    [
        StudentCourse(f, "AB1", "BF", kurszahl=4, stdzahl=(3, 3, 3, 3))
        for f in ["D", "E", "F", "L"]
    ]
)
BASISFAECHER.extend(
    [StudentCourse(f, "AB1", "BF", kurszahl=4, stdzahl=(2, 2, 2, 2)) for f in ["Mu", "BK"]]
)
BASISFAECHER.extend(
    [
        StudentCourse(f, "AB2", "BF", kurszahl=4, stdzahl=(2, 2, 2, 2))
        for f in ["G", "Rel", "Eth"]
    ]
)

# 3-stündige Variante von W/T
BASISFAECHER.extend([StudentCourse("W/T", "AB2", "BF", kurszahl=4, stdzahl=(3, 3, 3, 3))])

BASISFAECHER.extend([StudentCourse("Geo", "AB2", "BF", kurszahl=2, stdzahl=(2, 2, 0, 0))])

BASISFAECHER.extend([StudentCourse("Gk", "AB2", "BF", kurszahl=2, stdzahl=(0, 0, 2, 2))])

BASISFAECHER.append(StudentCourse("Sp", "Sp", "BF", kurszahl=4, stdzahl=(2, 2, 2, 2)))

# Wahlfächer
WAHLFAECHER = [
    StudentCourse(f, "AB3", "WF", kurszahl=4, stdzahl=(2, 2, 2, 2))
    for f in ["Astro", "GeoWF"]
]
WAHLFAECHER.extend(
    [StudentCourse(f, "AB2", "WF", kurszahl=4, stdzahl=(2, 2, 0, 0)) for f in ["Psy"]]
)
WAHLFAECHER.extend(
    [StudentCourse(f, "AB1", "WF", kurszahl=4, stdzahl=(2, 2, 2, 2)) for f in ["Lit./Th."]]
)
