from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class Pokemon(BaseModel):
    id:int
    nombre:str
    vida:int=100
    ataque:int
    vivo:bool=True
    type:str


p1 = Pokemon(id=1, nombre="Bulbasaur", vida=100, ataque=15, vivo=True, type="Planta/Veneno")
p2 = Pokemon(id=25, nombre="Pikachu", vida=100, ataque=16, vivo=True, type="Eléctrico")
p3 = Pokemon(id=104, nombre="Cubone", vida=100, ataque=17, vivo=True, type="Tierra")
p4 = Pokemon(id=4, nombre="Charmander", vida=100, ataque=18, vivo=True, type="Fuego")
p5 = Pokemon(id=7, nombre="Squirtle", vida=100, ataque=15, vivo=True, type="Agua")
p6 = Pokemon(id=39, nombre="Jigglypuff", vida=100, ataque=14, vivo=True, type="Normal/Hada")
p7 = Pokemon(id=52, nombre="Meowth", vida=100, ataque=15, vivo=True, type="Normal")
p8 = Pokemon(id=133, nombre="Eevee", vida=100, ataque=16, vivo=True, type="Normal")
p9 = Pokemon(id=92, nombre="Gastly", vida=100, ataque=17, vivo=True, type="Fantasma/Veneno")
p10 = Pokemon(id=54, nombre="Psyduck", vida=100, ataque=15, vivo=True, type="Agua")
p11 = Pokemon(id=66, nombre="Machop", vida=100, ataque=18, vivo=True, type="Lucha")
p12 = Pokemon(id=147, nombre="Dratini", vida=100, ataque=19, vivo=True, type="Dragón")
p13 = Pokemon(id=37, nombre="Vulpix", vida=100, ataque=16, vivo=True, type="Fuego")
p14 = Pokemon(id=58, nombre="Growlithe", vida=100, ataque=17, vivo=True, type="Fuego")
p15 = Pokemon(id=63, nombre="Abra", vida=100, ataque=14, vivo=True, type="Psíquico")
p16 = Pokemon(id=67, nombre="Machoke", vida=100, ataque=19, vivo=True, type="Lucha")
p17 = Pokemon(id=74, nombre="Geodude", vida=100, ataque=16, vivo=True, type="Roca/Tierra")
p18 = Pokemon(id=77, nombre="Ponyta", vida=100, ataque=17, vivo=True, type="Fuego")
p19 = Pokemon(id=79, nombre="Slowpoke", vida=100, ataque=14, vivo=True, type="Agua/Psíquico")
p20 = Pokemon(id=81, nombre="Magnemite", vida=100, ataque=16, vivo=True, type="Eléctrico/Acero")
p21 = Pokemon(id=84, nombre="Doduo", vida=100, ataque=15, vivo=True, type="Normal/Volador")
p22 = Pokemon(id=86, nombre="Seel", vida=100, ataque=15, vivo=True, type="Agua")
p23 = Pokemon(id=88, nombre="Grimer", vida=100, ataque=16, vivo=True, type="Veneno")
p24 = Pokemon(id=90, nombre="Shellder", vida=100, ataque=15, vivo=True, type="Agua")
p25 = Pokemon(id=95, nombre="Onix", vida=100, ataque=18, vivo=True, type="Roca/Tierra")
p26 = Pokemon(id=96, nombre="Drowzee", vida=100, ataque=14, vivo=True, type="Psíquico")
p27 = Pokemon(id=98, nombre="Krabby", vida=100, ataque=17, vivo=True, type="Agua")
p28 = Pokemon(id=100, nombre="Voltorb", vida=100, ataque=16, vivo=True, type="Eléctrico")
p29 = Pokemon(id=102, nombre="Exeggcute", vida=100, ataque=15, vivo=True, type="Planta/Psíquico")
p30 = Pokemon(id=105, nombre="Marowak", vida=100, ataque=18, vivo=True, type="Tierra")
p31 = Pokemon(id=108, nombre="Lickitung", vida=100, ataque=15, vivo=True, type="Normal")
p32 = Pokemon(id=109, nombre="Koffing", vida=100, ataque=16, vivo=True, type="Veneno")
p33 = Pokemon(id=111, nombre="Rhyhorn", vida=100, ataque=18, vivo=True, type="Tierra/Roca")
p34 = Pokemon(id=113, nombre="Chansey", vida=100, ataque=13, vivo=True, type="Normal")
p35 = Pokemon(id=114, nombre="Tangela", vida=100, ataque=16, vivo=True, type="Planta")
p36 = Pokemon(id=116, nombre="Horsea", vida=100, ataque=15, vivo=True, type="Agua")
p37 = Pokemon(id=118, nombre="Goldeen", vida=100, ataque=15, vivo=True, type="Agua")
p38 = Pokemon(id=120, nombre="Staryu", vida=100, ataque=16, vivo=True, type="Agua")
p39 = Pokemon(id=122, nombre="MrMime", vida=100, ataque=15, vivo=True, type="Psíquico/Hada")
p40 = Pokemon(id=123, nombre="Scyther", vida=100, ataque=19, vivo=True, type="Bicho/Volador")
p41 = Pokemon(id=124, nombre="Jynx", vida=100, ataque=17, vivo=True, type="Hielo/Psíquico")
p42 = Pokemon(id=125, nombre="Electabuzz", vida=100, ataque=18, vivo=True, type="Eléctrico")
p43 = Pokemon(id=126, nombre="Magmar", vida=100, ataque=18, vivo=True, type="Fuego")
p44 = Pokemon(id=127, nombre="Pinsir", vida=100, ataque=19, vivo=True, type="Bicho")
p45 = Pokemon(id=128, nombre="Tauros", vida=100, ataque=18, vivo=True, type="Normal")
p46 = Pokemon(id=129, nombre="Magikarp", vida=100, ataque=10, vivo=True, type="Agua")
p47 = Pokemon(id=131, nombre="Lapras", vida=100, ataque=18, vivo=True, type="Agua/Hielo")
p48 = Pokemon(id=132, nombre="Ditto", vida=100, ataque=15, vivo=True, type="Normal")
p49 = Pokemon(id=134, nombre="Vaporeon", vida=100, ataque=18, vivo=True, type="Agua")
p50 = Pokemon(id=135, nombre="Jolteon", vida=100, ataque=18, vivo=True, type="Eléctrico")


new_pokemon:list[Pokemon]=[
p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,
p11,p12,p13,p14,p15,p16,p17,p18,p19,p20,
p21,p22,p23,p24,p25,p26,p27,p28,p29,p30,
p31,p32,p33,p34,p35,p36,p37,p38,p39,p40,
p41,p42,p43,p44,p45,p46,p47,p48,p49,p50
]

@app.get("/allpokemon")
def show_all_pokemon():
    return new_pokemon


@app.get("/onepokemon")
def show_one_pokemon(pos:int=0):
    for pokemon in new_pokemon:
        if(pokemon.id==pos):
            return new_pokemon[pos]
    else:
        return{"Pokemon no encontrado"}

@app.get("/showonepokemonbyId/{id}")
def show_one_pokemon_by_id(id:int):
    for pokemonid in new_pokemon:
        if(pokemonid.id==id):
            return pokemonid
    else:
        return{"Pokemon no encontrado"}


@app.get("/pokemonbattle/{id}/{id}")
def pokemon_battle(id:int):
    for pokemonid in new_pokemon:
        if(pokemonid.id==id):
            return pokemonid
    else:
        return{"Pokemon no encontrado"}

