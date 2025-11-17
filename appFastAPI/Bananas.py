from pydantic import BaseModel

class Banana (BaseModel):
    quantidade: int
    especie: str
    personalidade: str

    def comunicar(self):
        match self.especie:
            case "nanica":
                return "represento 50% das bananas comercializadas no Brasil"

            case "prata":
                return "sou a banana preferida para quem pratica esportes"

            case "maça":
                return "tenho sabor adocicado e textura firme"

            case "ouro":
                return "sou a banana mais doce e valorizada do mercado"

            case _:
                return "sou uma especie que nao foi cadastrada pq nao apareceu automaticamente no VSCode"            