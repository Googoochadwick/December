a = "gorbbogrvgvbgbroobvrrbrvgobboborobbgrbbgrooobovbbgobrbrobrrbrboooorvrrborogvgrbobbovgboogorbbobbvobvrbgvroogvrogbgrvggrbvrovrbgbovorbgovbvobvbrbgogrovbobobgobgovgvovvvgvvvrrrbbggbgvooovvbgroggoboobvvbgbboorobvbvobgbbbbvrbobgbvrrbbrrvvboobvrbgvbobovobgovvgbvgvovbggvvovrggbrrborggrbrrorvogbrobrggoorogvgbrvbobogggoborrggrgbvobbogobgvovbvvvobvorvgobrbogorovbgvvbbobbgrrogrogbrrggoorovbbboobvvoorvggbbogovbbovgbrovgobvgrrrovgogggbobbooovvbbbrgogobggoovgrbbvgvbogrggogbrvogvbgbbrvvvvbboorboorrbbgorbgorrorrvgoobbbvbooooggvborgbgggbgorogbvbgogvvbobvbbbbogogvvovgvrbggbggrovooooobvbbgboobobvbvgrogovbbvbvrbgovoorbogorbrobggrggooovbbbrogbvgoboorgvbrogoogrgrgoovorororbvorvvrggbbvbrgvboovovrborggrbvbbgboooogvbborrrbvvrvrrrogvborobvrboorrrgbogooogorbrbbgrvgvbbvrvbbgovggrogbvbbbgvgroogoovbbbvvoorvvorroobobvoogbrorrobovgobbgbovbroovvggvroggovbbbvvbbovogogbgoogrgbvbrrogvvororvrbgoovbrrgobvoobvgoogrvborbgbbgrorbgvoorgoboobgvvvvgvbbbovobroorvgbbbbovgbvbvgrgbvbovbrbgbbrvvrgrgooooorbbobgorvgoogvgrrovvrbobrbbvrgbrvrvrvgboobvrrbgbvggggoovbbbbrovvbgbroboboborggbrgbgobrogboorrrbbvgvboorr"
ins = list(l for l in a)

path = ["o","y","g","b","v","r"]

test = ins

dist = 0
for i in test:
    f = True
    while f == True:
        if i != path[0]:
            dist += 1
            last = path.pop(0)
            path.append(last)
        elif i == path[0]:
                dist += 1
                last = path.pop(0)
                path.append(last)
                f = False
        print(i, path, dist)
print(dist)