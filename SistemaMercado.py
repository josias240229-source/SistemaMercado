import tkinter as tk
from tkinter import ttk, messagebox
from difflib import get_close_matches
import sqlite3
import os
#apenas um teste de commit
# ==========================================
# BANCO DE DADOS (SQLite)
# ==========================================
def iniciar_db():
    conn = sqlite3.connect("projeto_mercado.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS planilha (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        produto TEXT, quantidade TEXT, codigo TEXT, quem TEXT, data TEXT, status TEXT)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS historico (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        busca TEXT, depto TEXT, seccao TEXT, sub TEXT)''')
    conn.commit()
    conn.close()

# ==========================================
# BASE DE DADOS INTEGRAL
# ==========================================
base_dados = {
    "1. Mercearia (Alimentos Secos) 6": {
        "Mercearia Básica 51": {
            "Arroz e Grãos 208": ["arroz", "agulhinha", "integral", "feijão", "feijao", "carioca", "preto", "milhos"],
            "Açúcar e Adoçantes 203": ["açúcar", "acucar", "refinado", "mascavo", "adoçante"],
            "Óleos e Azeites 196": ["óleo", "oleo", "soja", "milho", "girassol", "azeite", "banha refinada"],
            "Farinhas e Grãos 201": ["farinha", "trigo", "mandioca", "fubá", "aveia", "granola", "amendoim", "lentilha", "gergelim", "grão de bico" "polvilho", "farinha de trigo", "farofa pronta"],
            "Fermentos e Complementos 274": ["fermento", "biologico", "bicarbonato", "coagulante"]
        },
        "Mercearia Salgada 49": {
            "Massas 238": ["espaguete", "penne", "lasanha", "macarrão", "instantâneo", "massa para pastel"],
            "Salgadinhos e Snacks 209": ["pipoca", "xilitos", "snack", "batata palha"],
            "Molhos e Condimentos 194": ["molho de tomate", "maionese", "ketchup", "mostarda", "vinagre", "shoyu"],
            "Temperos e especiarias 241": ["pimenta", "sal", "corante", "páprica", "oregano", "louro", "caldo", "alho", "semente de sucupira", "erva doce", "lemon pepper", "açafrão", "chimichurry", "canela", "cominho", "alecrim", "cravo"],
            "Enlatados e Conservas 1457": ["milho lata", "ervilha", "sardinha", "atum", "palmito", "azeitona", "ameixa seca", "figo"]
        },
        "Produtos Naturais 34": {
            "Alimentos Naturais 28": ["chia", "linhaça", "knoa", "demerara", "psylium", "herbavida", "ervas e grãos", "sene"],
            "Compostos Naturais 100": ["suplemento", "xarope", "aguardente", "garrafada", "mel"]
        },
        "Mercearia Doce 21": {
            "Biscoitos e Bolachas 145": ["recheado", "água e sal", "cookies", "wafer", "biscoito", "bolacha"],
            "Matinais 1460": ["cafe", "chas", "achocolatado", "cereal", "sucrilhos"],
            "Doces e Sobremesas 164": ["chocolate", "bombom", "panetone", "geleia", "leite condensado", "creme de leite", "gelatina", "chantilly", "chiclete", "balinha", "gelatina", "doce de banana", "bananada","frutas cristalizadas", "granulado", "pe de molque"],
            "sucos e bebidas istantaneas 16": ["sucos de pacote"],
        },
        "Nutrição Infantil 40": {
            "Leites e Fórmulas 167": ["leite em pó", "fórmula", "papinha", "láctea", "iorgute", "mucilon", "cremogema"]
        }
    },
    "2. Bebidas 7": {
        "Não Alcoólicas 24": {
            "Águas e Chás 213": ["água", "agua", "mineral", "agua de coco", "chá pronto"],
            "Energeticos e isotonicos 233": ["energetico", "isotonico", "proteica", "whey"],
            "Refrigerantes 137": ["coca cola", "guaraná", "fanta", "citrus"],
            "Sucos e Néctares 82": ["suco de caixinha", "integral", "néctar", "refresco", "tang"]
        },
        "Cervejas 22": {
            "Cervejas Comuns 259": ["cerveja","pilsen", "lager", "skol", "brahma", "antarctica"],
            "Cervejas Especiais 260": ["ipa", "stout", "weiss", "trigo", "artesanal"]
        },
        "Vinhos e Destilados 44": {
            "Destilados 174": ["whisky", "vodka", "gin", "cachaça", "rum", "tequila", "corote", "cachaça", "pitu"],
            "Vinhos e Espumantes 202": ["vinho", "tinto", "branco", "rosé", "espumante"]
        }
    },
    "3. Perecíveis 17": {
        "Açougue 13": {
            "Bovinos 22": ["picanha", "filé", "carne moída", "alcatra", "bovino"],
            "Suínos e Aves 242": ["lombo", "costela", "frango", "peito", "coxa", "peixe", "suino", "bacon"],
            "Embutidos 243": ["linguiça", "linguica", "salsicha"],
            "Ovos 426": ["ovo", "granja", "caipira", "codorna"],
            "Frios Fatiados 257": ["presunto", "mortadela", "salame", "peito de peru"],
        },
        "Frios e Laticínios 73": {
            "Derivados do Leite 244": ["iogurte", "manteiga", "requeijão", "queijo", "mussarela", "margarina"],
            "Queijos Especiais 251": ["parmesão", "gorgonzola", "brie"],
            "Frios Fatiados 257": ["presunto", "mortadela", "salame", "peito de peru"]
        },
        "Hortifrúti 30": {
            "Frutas 258": ["fruta", "maçã", "banana", "laranja", "uva", "exótica"],
            "Legumes e Verduras 266": ["tomate", "batata", "cebola", "folhagem", "alface", "raiz"],
            "Processados 270": ["salada pronta", "fruta cortada", "suco natural"]
        },
        "Congelados 62": {
            "Pratos Prontos 218": ["lasanha", "pizza", "hambúrguer", "pão de queijo", "empanado", "nugget", "alimentos congelados"],
            "Vegetais e Batatas 272": ["batata frita", "brócolis", "mix legumes"],
            "Sobremesas e Polpas 273": ["sorvete", "picolé", "polpa"]
        },
        "Padaria 57": {
            "Pães 134": ["pão", "pao", "francês", "forma", "artesanal"],
            "Confeitaria 217": ["bolo", "torta", "doce fino", "assado"],
            "Salgados 36": ["pastel", "empada", "risoles", "coxinha"]
        }
    },
    "4. Higiene, Saúde e Beleza 11": {
        "Cabelos 47": {
            "Shampoo e Condicionador 177": ["shampoo", "condicionador", "anticaspa"],
            "Finalizadores e Tinturas 200": ["creme de pentear", "gel pra cabelo", "coloração", "tintura", "mascara", "alisante", "neutralizante", "creme de relaxamento", "tinta de cabelo", "cera modeladora", "desfrizante", "reparação pos quimica", "antifrizz", "tonico capilar", "pincel de cabelo", "ativador de cachos"],
        },
        "Higiene Pessoal 3": {
            "Sabonetes 181": ["sabonete", "barra", "líquido"],
            "Desodorantes 125": ["desodorante", "aerosol", "roll-on"],
            "Higiene Oral 9": ["creme dental", "escova de dente", "fio dental", "enxaguante"],
            "Preservativos 337": ["preservativo", "camisinha"],
            "Papel Higiênico 172": ["papel higiênico", "papel higienico"]
        },
        "Cuidados Específicos 58": {
            "Corpo e Rosto 214": ["hidratante", "protetor solar", "barbear", "algodão", "hastes", "depilador", "agua oxigenada", "algodao", "contonete", "desodorante corporal", "oleo corporal", "creme de pele", "fixador de maquiagem", "cera de depilacao", "descolorante", "bronzeador", "creme depilatorio", "espuma de barbear", "esfoliante", "creme para pes e maos", "cicatrizante", "sebo de carneiro", "banho de creme"],
            "Acessorios 224": ["pente", "prisilia", "tiara", "piranha", "bucha banho", "esponja de banho", "escova pra cabelo", "escova capilar", "grampo de cabelo", "escova de barba", "espelho"],
            "Higiene Íntima 279": ["absorvente", "protetor diário", "sabonete íntimo"]
        },
        "Cosméticos 82": {
            "Manicure 327": ["esmalte", "base unha", "removedor", "acetona", "tira unhas alongadas", "amaciante de cuticulas", "esponja removedora de esmalte", "base de unhas"],
            "Perfumaria 392": ["perfume", "perfumaria"],
            "maquiagens 1509": ["batom", "lapis de olho", "gloss", "anel de luxo"],
        },
        "Infantil 52": {
            "Fraldas e Lenços 280": ["fralda", "lenço umedecido"],
            "Banho Bebê 187": ["shampoo bebê", "talco", "pomada", "fragrancia infantil", "fragrancia para bebe", "colonia infantil"],
            "Puericultura 282": ["chupeta", "mordedor", "mamadeira"]
        }
    },
    "5. Limpeza 9": {
        "Roupas 32": {
            "Lavagem 120": ["sabão em po", "sabao liquido", "tira-manchas"],
            "Acabamento 124": ["amaciante de roupa", "downy", "confort"]
        },
        "Cozinha 36": {
            "Louças 136": ["detergente", "limpa louça", "sabão barra"]
        },
        "Casa Geral 28": {
            "Pisos e Superfícies 132": ["desinfetante", "água sanitária", "cloro", "peroba", "lysoform"],
            "Inseticidas 163": ["inseticida", "baygon", "raid", "repelente", "aromatizador"],
            "Limpadores Multiuso 148": ["veja", "vanish", "multiuso"],
            "Limpeza Sanitária 157": ["pedra sanitária", "tira-limo", "desentupidor"],
            "Acessórios 207": ["esponja de louça", "esponja para lavar louça", "lã de aço", "pano", "vassoura", "rodo", "cabo de vassoura", "saco de lixo"],
        }
    },
    "6. Bazar e Utilidades 12": {
        "Brinquedos e Lazer 6": {
            "Esporte e Lazer 339": ["bola", "bomba encher", "boia"],
            "Brinquedos 1435": ["brinquedo", "boneca", "carrinho"]
        },
        "Pet Shop 69": {
            "Alimentos 239": ["ração", "racao", "sachê", "petisco"],
            "Higiene Pet 287": ["shampoo pet", "tapete higiênico", "coleira", "perfume para pet", "colonia para pet"],
            "Farmácia Animal 381": ["carrapaticida", "barrage", "lapecid", "mata bicheira"]
        },
        "Utilidades 15": {
            "Cozinha e Mesa 204": ["panela", "talher", "potes", "vidro", "garrafa térmica", "bule", "caçarola", "cake board", "caneca", "pratos", "copos", "bandeja", "espatula", "concha", "colher", "garfo", "faca", "assadeira", "bacia", "saladeira"],
            "Organização 285": ["caixa organizadora", "cabide", "cesto", "balde", "dispenser de sabao", "dispenser de creme", "pote de por creme", "pote de colocar creme"],
            "armarinho 1477": ["elastico de baladeira", "linha de pipa", "vela", "chaveiro", "boca de fogao", "cabo de tampa","vara de pesca", "linha de pesca", "anzol", "isca", "espeto", "palito de dente", "guarda sol", "porta lata", "chumbinho", "chumbada", "isqueiro", "encastor"],
        },
        "Papelaria 75": {
            "Cadernos 669": ["caderno", "agenda", "bloco"],
            "Caligrafia 288": ["lápis", "caneta", "pincel", "marca texto"],
            "Pinturas 386": ["tinta guaxe", "giz de cera", "lápis de cor"],
            "Bolsas e Mochilas 1494": ["mochila", "estojo", "bolsa"],
            "Utilidades Escritorio 275": ["grampeador", "extrator", "carimbo"]
        },
        "Textil 60": {
            "Calçados 1473": ["chinelo", "chuteira", "sapato"],
            "Cama Mesa Banho 97": ["toalha", "roupa de cama", "lençol"],
            "Lãs e Barbantes 359": ["lã", "barbante", "linha"]
        },
        "Tabacaria 113": {
            "Fumos e Acessórios 372": ["fumo", "tabaco", "palheiro"],
            "Acessórios Vestuário 230": ["guarda chuva", "guarda-chuva", "capa chuva"]
        },
        "Descartáveis 42": {
            "Descartáveis 8": ["copo plástico", "prato plástico", "guardanapo", "papel toalha"],
            "Embalagens 286": ["papel alumínio", "papel filme", "papel manteiga", "filtro de papel"],
            "Festas 1475": ["vela festa", "bexiga", "forminha"]
        }
    },
    "7. Eletro 18": {
        "Eletroportáteis 77": {
            "Cozinha 291": ["liquidificador", "batedeira", "air fryer", "cafeteira"],
            "Cuidados 292": ["secador", "chapinha", "barbeador", "aquecedor de cera", "difusor retratil"],
            "Casa 294": ["ferro", "aspirador", "lavadora pressão"]
        },
        "Telefonia e Áudio 78": {
            "Celulares 296": ["smartphone", "celular", "carregador", "capa"],
            "Áudio e Vídeo 314": ["bluetooth", "caixa som", "fone"]
        },
        "Acessórios 64": {
            "Pilhas e Baterias 223": ["pilha", "bateria"],
        }
    },
    "8. Automotivo e Manutenção 10": {
        "Automotivo 27": {
            "Lubrificantes 277": ["óleo motor", "fluido freio", "radiador", "agua desmineralizada"],
            "Estética Auto 227": ["cera car", "pretinho", "silicone painel"],
            "Pneus 155": ["pneu", "camara de ar", "carriola", "carretinha"],
            "Peças 232": ["palheta", "tapete carro", "calota", "lampada carro", "filtro de ar", "cabo de acelerador", "cabo de freio", "disco de freio", "bagageiro", "banco da moto", "banco de moto", "bateria de moto"],
            "Vestuarios 315": ["luvas moto", "capacete"]
        },
        "Construção 67": {
            "Básico 235": ["cimento", "argamassa", "rejunte", "tinta parede", "broxa"],
            "Hidráulica 318": ["tubo pvc", "cano", "torneira", "sifão", "caixa acoplada"],
            "Elétrica 276": ["fio", "cabo eletrico", "disjuntor", "tomada", "lampada"],
            "Iluminação 321": ["refletor", "luminaria", "led tubular"],
            "EPI 319": ["luvas proteção", "mascara proteção", "botinas"],
            "Tintas e Sprays 364": ["tinta spray", "spray automotivo"],
            "Colas e Vedação 340": ["supercola", "manta vedação", "dupla face"],
            "Fechaduras 377": ["fechadura", "cadeado", "tranca"]
        },
        "Ferramentas 79": {
            "Manuais 322": ["martelo", "alicante", "chave fenda", "trena", "furador de coco"],
            "Elétricas 323": ["furadeira", "parafusadeira", "serra"],
            "Ferragens 324": ["parafuso", "prego", "bucha", "abraçadeira"]
        },
        "Jardinagem e Camping 29": {
            "Manutenção Jardim 325": ["mangueira", "pulverizador", "terra vegetal", "fertilizante"],
            "Camping 326": ["barraca", "colchão inflável", "churrasqueira", "carvão", "carvão vegetal", "caixa termica", "grelha", "caixa de isopor", "fosforo", "lanterna", "recipiente isotermico", "chapeu", "cantil", "colchão solteiro", "acendedor em gel", "botijao estacionario"],
            "Piscinas 135": ["cloro", "pastilha cloro", "regulador ph"]
        }
    }
}

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3
from difflib import get_close_matches

# --- 1. BASE DE DADOS COMPLETA (NÃO REMOVA NADA AQUI) ---
base_dados = {
    "1. Mercearia (Alimentos Secos) 6": {
        "Mercearia Básica 51": {
            "Arroz e Grãos 208": ["arroz", "agulhinha", "integral", "feijão", "feijao", "carioca", "preto", "milhos"],
            "Açúcar e Adoçantes 203": ["açúcar", "acucar", "refinado", "mascavo", "adoçante"],
            "Óleos e Azeites 196": ["óleo", "oleo", "soja", "milho", "girassol", "azeite", "banha refinada"],
            "Farinhas e Grãos 201": ["farinha", "trigo", "mandioca", "fubá", "aveia", "granola", "amendoim", "lentilha", "gergelim", "grão de bico", "polvilho", "farinha de trigo", "farofa pronta"],
            "Fermentos e Complementos 274": ["fermento", "biologico", "bicarbonato", "coagulante"]
        },
        "Mercearia Salgada 49": {
            "Massas 238": ["espaguete", "penne", "lasanha", "macarrão", "instantâneo", "massa para pastel"],
            "Salgadinhos e Snacks 209": ["pipoca", "xilitos", "snack", "batata palha"],
            "Molhos e Condimentos 194": ["molho de tomate", "maionese", "ketchup", "mostarda", "vinagre", "shoyu"],
            "Temperos e especiarias 241": ["pimenta", "sal", "corante", "páprica", "oregano", "louro", "caldo", "alho", "semente de sucupira", "erva doce", "lemon pepper", "açafrão", "chimichurry", "canela", "cominho", "alecrim", "cravo"],
            "Enlatados e Conservas 1457": ["milho lata", "ervilha", "sardinha", "atum", "palmito", "azeitona", "ameixa seca", "figo"]
        },
        "Produtos Naturais 34": {
            "Alimentos Naturais 28": ["chia", "linhaça", "knoa", "demerara", "psylium", "herbavida", "ervas e grãos"],
            "Compostos Naturais 100": ["suplemento", "xarope", "aguardente", "garrafada", "mel"]
        },
        "Mercearia Doce 21": {
            "Biscoitos e Bolachas 145": ["recheado", "água e sal", "cookies", "wafer", "biscoito", "bolacha"],
            "Matinais 1460": ["cafe", "chas", "achocolatado", "cereal", "sucrilhos"],
            "Doces e Sobremesas 164": ["chocolate", "bombom", "panetone", "geleia", "leite condensado", "creme de leite", "gelatina", "chantilly", "chiclete", "balinha", "gelatina", "doce de banana", "bananada","frutas cristalizadas", "granulado", "pe de moleque"],
            "sucos e bebidas istantaneas 16": ["sucos de pacote"],
        },
        "Nutrição Infantil 40": {
            "Leites e Fórmulas 167": ["leite em pó", "fórmula", "papinha", "láctea", "iorgute", "mucilon", "cremogema"]
        }
    },
    "2. Bebidas 7": {
        "Não Alcoólicas 24": {
            "Águas e Chás 213": ["água", "agua", "mineral", "agua de coco", "chá pronto", "sene"],
            "Energeticos e isotonicos 233": ["energetico", "isotonico", "proteica", "whey"],
            "Refrigerantes 137": ["coca cola", "guaraná", "fanta", "citrus"],
            "Sucos e Néctares 82": ["suco de caixinha", "integral", "néctar", "refresco", "tang"]
        },
        "Cervejas 22": {
            "Cervejas Comuns 259": ["cerveja", "pilsen", "lager", "skol", "brahma", "antarctica"],
            "Cervejas Especiais 260": ["ipa", "stout", "weiss", "trigo", "artesanal"]
        },
        "Vinhos e Destilados 44": {
            "Destilados 174": ["whisky", "vodka", "gin", "cachaça", "rum", "tequila", "corote", "cachaça", "pitu"],
            "Vinhos e Espumantes 202": ["vinho", "tinto", "branco", "rosé", "espumante"]
        }
    },
    "3. Perecíveis 17": {
        "Açougue 13": {
            "Bovinos 22": ["picanha", "filé", "carne moída", "alcatra", "bovino"],
            "Suínos e Aves 242": ["lombo", "costela", "frango", "peito", "coxa", "peixe", "suino", "bacon"],
            "Embutidos 243": ["linguiça", "linguica", "salsicha"],
            "Ovos 426": ["ovo", "granja", "caipira", "codorna"],
            "Frios Fatiados 257": ["presunto", "mortadela", "salame", "peito de peru"],
        },
        "Frios e Laticínios 73": {
            "Derivados do Leite 244": ["iogurte", "manteiga", "requeijão", "queijo", "mussarela", "margarina"],
            "Queijos Especiais 251": ["parmesão", "gorgonzola", "brie"],
            "Frios Fatiados 257": ["presunto", "mortadela", "salame", "peito de peru"]
        },
        "Hortifrúti 30": {
            "Frutas 258": ["fruta", "maçã", "banana", "laranja", "uva", "exótica"],
            "Legumes e Verduras 266": ["tomate", "batata", "cebola", "folhagem", "alface", "raiz"],
            "Processados 270": ["salada pronta", "fruta cortada", "suco natural"]
        },
        "Congelados 62": {
            "Pratos Prontos 218": ["lasanha", "pizza", "hambúrguer", "pão de queijo", "empanado", "nugget", "alimentos congelados"],
            "Vegetais e Batatas 272": ["batata frita", "brócolis", "mix legumes"],
            "Sobremesas e Polpas 273": ["sorvete", "picolé", "polpa"]
        },
        "Padaria 57": {
            "Pães 134": ["pão", "pao", "francês", "forma", "artesanal"],
            "Confeitaria 217": ["bolo", "torta", "doce fino", "assado"],
            "Salgados 36": ["pastel", "empada", "risoles", "coxinha"]
        }
    },
    "4. Higiene, Saúde e Beleza 11": {
        "Cabelos 47": {
            "Shampoo e Condicionador 177": ["shampoo", "condicionador", "anticaspa"],
            "Finalizadores e Tinturas 200": ["creme de pentear", "gel pra cabelo", "coloração", "tintura", "mascara", "alisante", "neutralizante", "creme de relaxamento", "tinta de cabelo", "cera modeladora", "desfrizante", "reparação pos quimica", "antifrizz", "tonico capilar", "pincel de cabelo", "ativador de cachos"],
        },
        "Higiene Pessoal 3": {
            "Sabonetes 181": ["sabonete", "barra", "líquido"],
            "Desodorantes 125": ["desodorante", "aerosol", "roll-on"],
            "Higiene Oral 9": ["creme dental", "escova de dente", "fio dental", "enxaguante"],
            "Preservativos 337": ["preservativo", "camisinha"],
            "Papel Higiênico 172": ["papel higiênico", "papel higienico"]
        },
        "Cuidados Específicos 58": {
            "Corpo e Rosto 214": ["hidratante", "protetor solar", "barbear", "algodão", "hastes", "depilador", "agua oxigenada", "algodao", "contonete", "desodorante corporal", "oleo corporal", "creme de pele", "fixador de maquiagem", "cera de depilacao", "descolorante", "bronzeador", "creme depilatorio", "espuma de barbear", "esfoliante", "creme para pes e maos", "cicatrizante", "sebo de carneiro", "banho de creme"],
            "Acessorios 224": ["pente", "prisilia", "tiara", "piranha", "bucha banho", "esponja de banho", "escova pra cabelo", "escova capilar", "grampo de cabelo", "escova de barba", "espelho"],
            "Higiene Íntima 279": ["absorvente", "protetor diário", "sabonete íntimo"]
        },
        "Cosméticos 82": {
            "Manicure 327": ["esmalte", "base unha", "removedor", "acetona", "tira unhas alongadas", "amaciante de cuticulas", "esponja removedora de esmalte", "base de unhas"],
            "Perfumaria 392": ["perfume", "perfumaria"],
            "maquiagens 1509": ["batom", "lapis de olho", "gloss", "anel de luxo"],
        },
        "Infantil 52": {
            "Fraldas e Lenços 280": ["fralda", "lenço umedecido"],
            "Banho Bebê 187": ["shampoo bebê", "talco", "pomada", "fragrancia infantil", "fragrancia para bebe", "colonia infantil"],
            "Puericultura 282": ["chupeta", "mordedor", "mamadeira"]
        }
    },
    "5. Limpeza 9": {
        "Roupas 32": {
            "Lavagem 120": ["sabão em po", "sabao liquido", "tira-manchas"],
            "Acabamento 124": ["amaciante de roupa", "downy", "confort"]
        },
        "Cozinha 36": {
            "Louças 136": ["detergente", "limpa louça", "sabão barra"]
        },
        "Casa Geral 28": {
            "Pisos e Superfícies 132": ["desinfetante", "água sanitária", "cloro", "peroba", "lysoform"],
            "Inseticidas 163": ["inseticida", "baygon", "raid", "repelente", "aromatizador"],
            "Limpadores Multiuso 148": ["veja", "vanish", "multiuso"],
            "Limpeza Sanitária 157": ["pedra sanitária", "tira-limo", "desentupidor"],
            "Acessórios 207": ["esponja de louça", "esponja para lavar louça", "lã de aço", "pano", "vassoura", "rodo", "cabo de vassoura", "saco de lixo"],
        }
    },
    "6. Bazar e Utilidades 12": {
        "Brinquedos e Lazer 6": {
            "Esporte e Lazer 339": ["bola", "bomba encher", "boia"],
            "Brinquedos 1435": ["brinquedo", "boneca", "carrinho"]
        },
        "Pet Shop 69": {
            "Alimentos 239": ["ração", "racao", "sachê", "petisco"],
            "Higiene Pet 287": ["shampoo pet", "tapete higiênico", "coleira", "perfume para pet", "colonia para pet"],
            "Farmácia Animal 381": ["carrapaticida", "barrage", "lapecid", "mata bicheira"]
        },
        "Utilidades 15": {
            "Cozinha e Mesa 204": ["panela", "talher", "potes", "vidro", "garrafa térmica", "bule", "caçarola", "cake board", "caneca", "pratos", "copos", "bandeja", "espatula", "concha", "colher", "garfo", "faca", "assadeira", "bacia", "saladeira"],
            "Organização 285": ["caixa organizadora", "cabide", "cesto", "balde", "dispenser de sabao", "dispenser de creme", "pote de por creme", "pote de colocar creme"],
            "armarinho 1477": ["elastico de baladeira", "linha de pipa", "vela", "chaveiro", "boca de fogao", "cabo de tampa","vara de pesca", "linha de pesca", "anzol", "isca", "espeto", "palito de dente", "guarda sol", "porta lata", "chumbinho", "chumbada", "isqueiro", "encastor"],
        },
        "Papelaria 75": {
            "Cadernos 669": ["caderno", "agenda", "bloco"],
            "Caligrafia 288": ["lápis", "caneta", "pincel", "marca texto"],
            "Pinturas 386": ["tinta guaxe", "giz de cera", "lápis de cor"],
            "Bolsas e Mochilas 1494": ["mochila", "estojo", "bolsa"],
            "Utilidades Escritorio 275": ["grampeador", "extrator", "carimbo"]
        },
        "Textil 60": {
            "Calçados 1473": ["chinelo", "chuteira", "sapato"],
            "Cama Mesa Banho 97": ["toalha", "roupa de cama", "lençol"],
            "Lãs e Barbantes 359": ["lã", "barbante", "linha"]
        },
        "Tabacaria 113": {
            "Fumos e Acessórios 372": ["fumo", "tabaco", "palheiro"],
            "Acessórios Vestuário 230": ["guarda chuva", "guarda-chuva", "capa chuva"]
        },
        "Descartáveis 42": {
            "Descartáveis 8": ["copo plástico", "prato plástico", "guardanapo", "papel toalha"],
            "Embalagens 286": ["papel alumínio", "papel filme", "papel manteiga", "filtro de papel"],
            "Festas 1475": ["vela festa", "bexiga", "forminha"]
        }
    },
    "7. Eletro 18": {
        "Eletroportáteis 77": {
            "Cozinha 291": ["liquidificador", "batedeira", "air fryer", "cafeteira"],
            "Cuidados 292": ["secador", "chapinha", "barbeador", "aquecedor de cera", "difusor retratil"],
            "Casa 294": ["ferro", "aspirador", "lavadora pressão"]
        },
        "Telefonia e Áudio 78": {
            "Celulares 296": ["smartphone", "celular", "carregador", "capa"],
            "Áudio e Vídeo 314": ["bluetooth", "caixa som", "fone"]
        },
        "Acessórios 64": {
            "Pilhas e Baterias 223": ["pilha", "bateria"],
        }
    },
    "8. Automotivo e Manutenção 10": {
        "Automotivo 27": {
            "Lubrificantes 277": ["óleo motor", "fluido freio", "radiador", "agua desmineralizada"],
            "Estética Auto 227": ["cera car", "pretinho", "silicone painel"],
            "Pneus 155": ["pneu", "camara de ar", "carriola", "carretinha"],
            "Peças 232": ["palheta", "tapete carro", "calota", "lampada carro", "filtro de ar", "cabo de acelerador", "cabo de freio", "disco de freio", "bagageiro", "banco da moto", "banco de moto", "bateria de moto"],
            "Vestuarios 315": ["luvas moto", "capacete"]
        },
        "Construção 67": {
            "Básico 235": ["cimento", "argamassa", "rejunte", "tinta parede", "broxa"],
            "Hidráulica 318": ["tubo pvc", "cano", "torneira", "sifão", "caixa acoplada"],
            "Elétrica 276": ["fio", "cabo eletrico", "disjuntor", "tomada", "lampada"],
            "Iluminação 321": ["refletor", "luminaria", "led tubular"],
            "EPI 319": ["luvas proteção", "mascara proteção", "botinas"],
            "Tintas e Sprays 364": ["tinta spray", "spray automotivo"],
            "Colas e Vedação 340": ["supercola", "manta vedação", "dupla face"],
            "Fechaduras 377": ["fechadura", "cadeado", "tranca"]
        },
        "Ferramentas 79": {
            "Manuais 322": ["martelo", "alicante", "chave fenda", "trena", "furador de coco"],
            "Elétricas 323": ["furadeira", "parafusadeira", "serra"],
            "Ferragens 324": ["parafuso", "prego", "bucha", "abraçadeira"]
        },
        "Jardinagem e Camping 29": {
            "Manutenção Jardim 325": ["mangueira", "pulverizador", "terra vegetal", "fertilizante"],
            "Camping 326": ["barraca", "colchão inflável", "churrasqueira", "carvão", "carvão vegetal", "caixa termica", "grelha", "caixa de isopor", "fosforo", "lanterna", "recipiente isotermico", "chapeu", "cantil", "colchão solteiro", "acendedor em gel", "botijao estacionario"],
            "Piscinas 135": ["cloro", "pastilha cloro", "regulador ph"]
        }
    }
}

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3
from difflib import get_close_matches
import pyautogui
import time
import re
import os

# Importação necessária (instalar com: py -m pip install pynput)
try:
    from pynput import mouse
except ImportError:
    pass

# --- BASE DE DADOS ---
todas_keywords = []
try:
    for d_v in base_dados.values():
        for s_v in d_v.values():
            for k_list in s_v.values():
                todas_keywords.extend(k_list)
except NameError:
    base_dados = {}

def iniciar_db():
    conn = sqlite3.connect("projeto_mercado.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS historico (id INTEGER PRIMARY KEY, busca TEXT, depto TEXT, seccao TEXT, sub TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS planilha (id INTEGER PRIMARY KEY, produto TEXT, quantidade TEXT, codigo TEXT, quem TEXT, data TEXT, status TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS perdas (id INTEGER PRIMARY KEY, produto TEXT, codigo TEXT, valor REAL, quantidade INTEGER, total_perda REAL)")
    conn.commit()
    conn.close()

class ProjetoControloMercado:
    def __init__(self, root):
        self.root = root
        self.root.title("SISTEMA DE GESTÃO DE MERCADO PRO")
        self.root.geometry("1300x800")
        self.is_dark = False
        self.aba_ativa = "inicio"
        iniciar_db()
        
        self.f_menu_topo = tk.Frame(root, bg="#102027", height=80)
        self.f_menu_topo.pack(side="top", fill="x")
        self.f_menu_topo.pack_propagate(False)

        self.lbl_logo = tk.Label(self.f_menu_topo, text="MARKET|PRO", bg="#102027", fg="#B2FF59", 
                            font=("Impact", 24), padx=30)
        self.lbl_logo.pack(side="left", fill="y")
        
        tk.Frame(self.f_menu_topo, width=2, bg="#37474F").pack(side="left", fill="y", pady=20)

        self.f_btns_nav = tk.Frame(self.f_menu_topo, bg="#102027")
        self.f_btns_nav.pack(side="left", fill="y", padx=20)

        self.lista_botoes = {}
        self.criar_botao_menu("🏠 INÍCIO", self.tela_inicial, "inicio")
        self.criar_botao_menu("🔍 PESQUISA", self.tela_pesquisa, "pesquisa")
        self.criar_botao_menu("📋 PLANILHA", self.tela_planilha, "planilha")
        self.criar_botao_menu("📉 PERDAS", self.tela_perda, "perdas")
        
        self.btn_dark = tk.Button(self.f_menu_topo, text="🌙 MODO ESCURO (F3)", font=("Segoe UI", 9, "bold"),
                                  fg="white", bg="#263238", relief="flat", padx=20, cursor="hand2",
                                  command=self.toggle_dark)
        self.btn_dark.pack(side="right", padx=30, pady=22)

        self.f_conteudo = tk.Frame(root, bg="#E3F2FD")
        self.f_conteudo.pack(side="bottom", fill="both", expand=True)
        
        self.tela_inicial()

    def criar_botao_menu(self, texto, comando, chave):
        btn = tk.Button(self.f_btns_nav, text=texto, font=("Segoe UI", 11, "bold"), 
                        fg="#CFD8DC", bg="#102027", relief="flat", padx=25,
                        activebackground="#102027", activeforeground="#B2FF59",
                        cursor="hand2", command=comando)
        btn.pack(side="left", fill="y")
        self.lista_botoes[chave] = btn
        btn.bind("<Enter>", lambda e: btn.config(fg="#B2FF59") if self.aba_ativa != chave else None)
        btn.bind("<Leave>", lambda e: btn.config(fg="#CFD8DC") if self.aba_ativa != chave else None)

    def destacar_botao(self, chave):
        self.aba_ativa = chave
        for k, b in self.lista_botoes.items():
            if k == chave:
                b.config(fg="#B2FF59", font=("Segoe UI", 11, "bold", "underline"))
            else:
                b.config(fg="#CFD8DC", font=("Segoe UI", 11, "bold"))

    def limpar_conteudo(self):
        for w in self.f_conteudo.winfo_children(): w.destroy()

    def tela_inicial(self):
        self.limpar_conteudo(); self.destacar_botao("inicio")
        bg_at = "#121212" if self.is_dark else "#F5F7FA"
        fg_at = "white" if self.is_dark else "#102027"
        self.f_conteudo.config(bg=bg_at)
        
        tk.Label(self.f_conteudo, text="PAINEL DE CONTROLO PRINCIPAL", font=("Segoe UI Light", 28), bg=bg_at, fg=fg_at).pack(pady=(50, 10))
        tk.Label(self.f_conteudo, text="Selecione um módulo para começar", font=("Segoe UI", 12), bg=bg_at, fg="#78909C").pack(pady=(0, 50))

        f_container = tk.Frame(self.f_conteudo, bg=bg_at); f_container.pack(expand=True)

        modulos = [
            ("MÓDULO DE PESQUISA", "🔍", "#2196F3", "Localize departamentos e subseções rapidamente.", self.tela_pesquisa),
            ("CONTROLO DE PLANILHA", "📋", "#4CAF50", "Registe entradas e verifique o status de reposição.", self.tela_planilha),
            ("RELATÓRIO DE PERDAS", "📉", "#FF9800", "Monitorize quebras e prejuízos semanais.", self.tela_perda)
        ]

        for i, (tit, ic, cor, desc, cmd) in enumerate(modulos):
            card = tk.Frame(f_container, bg="white" if not self.is_dark else "#1E1E1E", highlightthickness=1, 
                            highlightbackground="#CFD8DC" if not self.is_dark else "#37474F", padx=20, pady=20)
            card.grid(row=0, column=i, padx=20, ipadx=10, ipady=10)
            
            tk.Label(card, text=ic, font=("Segoe UI", 50), bg=card["bg"], fg=cor).pack()
            tk.Label(card, text=tit, font=("Segoe UI", 14, "bold"), bg=card["bg"], fg=fg_at).pack(pady=(10, 5))
            tk.Label(card, text=desc, font=("Segoe UI", 10), bg=card["bg"], fg="#78909C", wraplength=180, justify="center").pack(pady=5)
            
            btn_card = tk.Button(card, text="ACESSAR", bg=cor, fg="white", font=("Segoe UI", 10, "bold"), 
                                relief="flat", padx=30, pady=10, cursor="hand2", command=cmd)
            btn_card.pack(pady=(20, 0))
            card.bind("<Enter>", lambda e, c=card: c.config(highlightbackground="#B2FF59"))
            card.bind("<Leave>", lambda e, c=card: c.config(highlightbackground="#CFD8DC" if not self.is_dark else "#37474F"))

    def tela_pesquisa(self):
        self.limpar_conteudo(); self.destacar_botao("pesquisa")
        bg_cor = "#121212" if self.is_dark else "#E3F2FD"
        self.f_conteudo.config(bg=bg_cor)
        paned = tk.PanedWindow(self.f_conteudo, orient="horizontal", bg=bg_cor, borderwidth=0); paned.pack(fill="both", expand=True)
        f_aux = tk.Frame(paned, bg="#BBDEFB" if not self.is_dark else "#1e1e1e", width=380); f_aux.pack_propagate(False); paned.add(f_aux)
        self.abas_aux = ttk.Notebook(f_aux); self.abas_aux.pack(fill="both", expand=True, padx=5, pady=5)
        aba_cons, aba_hist = tk.Frame(self.abas_aux), tk.Frame(self.abas_aux)
        self.abas_aux.add(aba_cons, text="CONSULTA"); self.abas_aux.add(aba_hist, text="HISTÓRICO")
        tree_cons = ttk.Treeview(aba_cons, show="tree"); tree_cons.pack(fill="both", expand=True)
        for depto, secoes in base_dados.items():
            id_d = tree_cons.insert("", "end", text=depto)
            for secao, subs in secoes.items():
                id_s = tree_cons.insert(id_d, "end", text=secao)
                for sub, k_list in subs.items():
                    id_sub = tree_cons.insert(id_s, "end", text=sub)
                    for k in k_list: tree_cons.insert(id_sub, "end", text=f"• {k.capitalize()}")
        tk.Button(aba_hist, text="LIMPAR HISTÓRICO", bg="#f44336", fg="white", command=self.limpar_historico_db).pack(fill="x")
        self.txt_hist = tk.Text(aba_hist, state="disabled", font=("Arial", 9)); self.txt_hist.pack(fill="both", expand=True); self.carregar_historico_db()
        f_b = tk.Frame(paned, bg=bg_cor); paned.add(f_b)
        tk.Label(f_b, text="PESQUISAR PRODUTO", font=("Segoe UI", 22, "bold"), bg=bg_cor, fg="white" if self.is_dark else "black").pack(pady=40)
        self.e_busca = tk.Entry(f_b, font=("Arial", 28), justify="center"); self.e_busca.pack(fill="x", padx=50); self.e_busca.bind("<Return>", self.executar_busca); self.e_busca.focus_set()
        self.res_var = tk.StringVar(value="..."); self.lb_res = tk.Label(f_b, textvariable=self.res_var, font=("Arial", 16, "bold"), bg="white", relief="solid", height=12, wraplength=500, justify="center"); self.lb_res.pack(fill="x", padx=50, pady=30)
        
        self.btn_run = tk.Button(f_b, text="▶ RUN (INTEGRAR AO SISTEMA)", font=("Segoe UI", 14, "bold"), bg="#FFD600", fg="black", padx=20, pady=15, cursor="hand2", command=self.executar_automacao)
        self.btn_run.pack(pady=(10, 0))
        
        self.btn_run_grade = tk.Button(f_b, text="▶ RUN INTEGRAR COM GRADE", font=("Segoe UI", 14, "bold"), bg="#FF5722", fg="white", padx=20, pady=15, cursor="hand2", command=self.executar_automacao_grade)
        self.btn_run_grade.pack(pady=(10, 0))
        
        tk.Label(f_b, text="Após clicar, clique no numero do departamento", font=("Segoe UI", 9, "italic"), bg=bg_cor, fg="#78909C").pack()

        if self.is_dark: self.aplicar_tema_escuro(self.f_conteudo)

    def executar_busca(self, event=None):
        q = self.e_busca.get().lower().strip()
        if not q: return
        palavras = q.split()
        melhor, max_p = None, 0
        for depto, secoes in base_dados.items():
            for secao, subs in secoes.items():
                for sub, k_list in subs.items():
                    p = sum(1 for pal in palavras if any(pal in k for k in k_list))
                    if p > max_p: max_p = p; melhor = (depto, secao, sub)
        if melhor and max_p > 0:
            d, sc, sb = melhor
            self.res_var.set(f"DEPARTAMENTO: {d}\n\nSECÇÃO: {sc}\n\nSUBSESSÃO: {sb}")
            self.lb_res.config(bg="#C8E6C9" if not self.is_dark else "#1B5E20"); self.salvar_hist_db(q, d, sc, sb)
        else:
            sug = get_close_matches(q, todas_keywords, n=1, cutoff=0.6)
            self.res_var.set(f"QUIS DIZER '{sug.upper()}'?" if sug else "NÃO LOCALIZADO")
            self.lb_res.config(bg="#FFF9C4" if sug else "#FFCDD2")

    def executar_automacao(self):
        res = self.res_var.get()
        if "DEPARTAMENTO:" not in res: return
        try:
            def pegar_num_final(texto):
                match = re.findall(r'(\d+)', texto)
                return match[-1] if match else ""

            linhas = res.split("\n\n")
            ids = [pegar_num_final(l) for l in linhas if l.strip()]

            # --- TURBO AUTO NAS COORDENADAS FIXAS 1432 684 ---
            time.sleep(0.05) 
            pyautogui.moveTo(1436, 599, duration=0.05)
            pyautogui.click() 
            pyautogui.hotkey('ctrl', 'a')
            pyautogui.hotkey('ctrl', 'c')
            time.sleep(0.08)
            
            conteudo_cru = self.root.clipboard_get().strip().replace(".", "").replace("-", "").replace(" ", "")
            
            if not conteudo_cru.isdigit():
                messagebox.showwarning("Aviso", "Campo inválido! O destino contém letras ou está vazio.")
                return

            for val in ids:
                if not val: continue
                pyautogui.hotkey('ctrl', 'a')
                pyautogui.press('backspace')
                pyautogui.write(val, interval=0.0) 
                pyautogui.press('enter', presses=2, interval=0.01)
            self.root.focus_force()
        except Exception: pass

    def executar_automacao_grade(self):
        # 1. Executa PRIMEIRO a automação original completa (digita TODOS os números)
        self.executar_automacao()
        
        # 2. SÓ DEPOIS executa a nova sequência de cliques solicitada
        try:
            time.sleep(0.1)  # Pausa para o sistema terminar a digitação anterior
            
            # Novo clique antes de tudo nas coordenadas 841, 341
            pyautogui.moveTo(845, 328, duration=0.05)
            pyautogui.click()
            time.sleep(0.05)
            
            # Clique na coordenada anterior 833, 514 seguido de enter
            pyautogui.moveTo(845, 449, duration=0.05)
            pyautogui.click()
            pyautogui.press('enter')
            time.sleep(0.05)
            
            self.root.focus_force()
        except Exception: pass

    def salvar_hist_db(self, q, d, sc, sb):
        conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor(); c.execute("INSERT INTO historico (busca, depto, seccao, sub) VALUES (?,?,?,?)", (q, d, sc, sb)); conn.commit(); conn.close(); self.carregar_historico_db()

    def carregar_historico_db(self):
        if not hasattr(self, 'txt_hist'): return
        self.txt_hist.config(state="normal"); self.txt_hist.delete("1.0", tk.END)
        conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor()
        for r in c.execute("SELECT busca, depto, seccao, sub FROM historico ORDER BY id DESC LIMIT 50"):
            self.txt_hist.insert("end", f"🔍 {r[0].upper()}\n📍 {r[1]} > {r[2]} > {r[3]}\n{'-'*35}\n")
        conn.close(); self.txt_hist.config(state="disabled")

    def limpar_historico_db(self):
        conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor(); c.execute("DELETE FROM historico"); conn.commit(); conn.close(); self.carregar_historico_db()

    def tela_planilha(self):
        self.limpar_conteudo(); self.destacar_botao("planilha")
        bg_cor = "#121212" if self.is_dark else "#E3F2FD"
        self.f_conteudo.config(bg=bg_cor)
        f_ins = tk.Frame(self.f_conteudo, bg=bg_cor, pady=15); f_ins.pack(fill="x")
        self.ent_p, self.ent_q, self.ent_c = tk.Entry(f_ins, width=15), tk.Entry(f_ins, width=5), tk.Entry(f_ins, width=15)
        self.ent_r, self.ent_d = ttk.Combobox(f_ins, width=10), tk.Entry(f_ins, width=12)
        self.ent_p.bind("<Return>", lambda e: self.ent_q.focus_set()); self.ent_q.bind("<Return>", lambda e: self.ent_c.focus_set())
        self.ent_c.bind("<Return>", lambda e: self.ent_r.focus_set()); self.ent_r.bind("<Return>", lambda e: self.ent_d.focus_set()); self.ent_d.bind("<Return>", lambda e: self.gravar_planilha())
        campos = [("Produto:", self.ent_p), ("Qtd:", self.ent_q), ("Cód:", self.ent_c), ("Quem:", self.ent_r), ("Data:", self.ent_d)]
        for i, (txt, obj) in enumerate(campos):
            tk.Label(f_ins, text=txt, bg=bg_cor, fg="white" if self.is_dark else "black", font=("Arial", 9, "bold")).grid(row=0, column=i*2, padx=5); obj.grid(row=0, column=i*2+1)
        self.ent_d.bind("<KeyRelease>", self.formatar_data)
        tk.Button(f_ins, text="GRAVAR", bg="#4CAF50", fg="white", command=self.gravar_planilha).grid(row=0, column=10, padx=5)
        tk.Button(f_ins, text="COPIAR TUDO", bg="#2196F3", fg="white", command=self.copiar_planilha).grid(row=0, column=11, padx=5)
        tk.Button(f_ins, text="LIMPAR TUDO", bg="#f44336", fg="white", command=self.limpar_planilha_db).grid(row=0, column=12, padx=5)
        self.tree_p = ttk.Treeview(self.f_conteudo, columns=("p","q","c","r","d","s"), show="headings")
        for col, head in [("p","Produto"),("q","Qtd"),("c","Código"),("r","Quem"),("d","Data"),("s","Ok")]:
            self.tree_p.heading(col, text=head); self.tree_p.column(col, anchor="center", width=120)
        self.tree_p.pack(fill="both", expand=True, padx=10, pady=10); self.tree_p.bind("<Double-1>", self.alternar_status_db)
        self.carregar_planilha_db(); self.ent_p.focus_set()
        if self.is_dark: self.aplicar_tema_escuro(self.f_conteudo)

    def gravar_planilha(self):
        v = (self.ent_p.get(), self.ent_q.get(), self.ent_c.get(), self.ent_r.get(), self.ent_d.get(), "⬜")
        if v[0] and v[2]:
            conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor()
            c.execute("INSERT INTO planilha (produto, quantidade, codigo, quem, data, status) VALUES (?,?,?,?,?,?)", v)
            conn.commit(); conn.close(); self.tela_planilha()

    def carregar_planilha_db(self):
        conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor()
        nomes = [r[0] for r in c.execute("SELECT DISTINCT quem FROM planilha WHERE quem != ''")]
        self.ent_r['values'] = list(set(["Dono", "Gerente"] + nomes))
        for r in c.execute("SELECT produto, quantidade, codigo, quem, data, status FROM planilha"): self.tree_p.insert("", "end", values=r)
        conn.close()

    def alternar_status_db(self, event):
        item = self.tree_p.selection()
        if not item: return
        v = list(self.tree_p.item(item, 'values'))
        novo = "✅" if v[5] == "⬜" else "⬜"
        conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor()
        c.execute("UPDATE planilha SET status=? WHERE produto=? AND codigo=?", (novo, v[0], v[2]))
        conn.commit(); conn.close(); self.tela_planilha()

    def limpar_planilha_db(self):
        if messagebox.askyesno("Limpar", "Apagar todos os dados da planilha?"):
            conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor(); c.execute("DELETE FROM planilha"); conn.commit(); conn.close(); self.tela_planilha()

    def copiar_planilha(self):
        res = ["PRODUTO | QTD | CÓD | QUEM | DATA | STATUS"]
        for i in self.tree_p.get_children(): res.append(" | ".join(map(str, self.tree_p.item(i, 'values'))))
        self.root.clipboard_clear(); self.root.clipboard_append("\n".join(res)); messagebox.showinfo("OK", "Planilha Copiada!")

    def tela_perda(self):
        self.limpar_conteudo(); self.destacar_botao("perdas")
        bg_cor = "#121212" if self.is_dark else "#E3F2FD"
        self.f_conteudo.config(bg=bg_cor)
        f_ins = tk.Frame(self.f_conteudo, bg=bg_cor, pady=15); f_ins.pack(fill="x")
        self.e_p_nome, self.e_p_cod, self.e_p_val, self.e_p_qtd = tk.Entry(f_ins, width=15), tk.Entry(f_ins, width=10), tk.Entry(f_ins, width=8), tk.Entry(f_ins, width=5)
        self.e_p_nome.bind("<Return>", lambda e: self.e_p_cod.focus_set()); self.e_p_cod.bind("<Return>", lambda e: self.e_p_val.focus_set())
        self.e_p_val.bind("<Return>", lambda e: self.e_p_qtd.focus_set()); self.e_p_qtd.bind("<Return>", lambda e: self.gravar_perda())
        tk.Label(f_ins, text="Produto:", bg=bg_cor, fg="white" if self.is_dark else "black").grid(row=0, column=0); self.e_p_nome.grid(row=0, column=1)
        tk.Label(f_ins, text="Cód:", bg=bg_cor, fg="white" if self.is_dark else "black").grid(row=0, column=2); self.e_p_cod.grid(row=0, column=3)
        tk.Label(f_ins, text="Val.Unit:", bg=bg_cor, fg="white" if self.is_dark else "black").grid(row=0, column=4); self.e_p_val.grid(row=0, column=5)
        tk.Label(f_ins, text="Qtd:", bg=bg_cor, fg="white" if self.is_dark else "black").grid(row=0, column=6); self.e_p_qtd.grid(row=0, column=7)
        tk.Button(f_ins, text="GRAVAR", bg="#4CAF50", fg="white", command=self.gravar_perda).grid(row=0, column=8, padx=5)
        tk.Button(f_ins, text="COPIAR TUDO", bg="#2196F3", fg="white", command=self.copiar_perdas).grid(row=0, column=9, padx=5)
        tk.Button(f_ins, text="LIMPAR", bg="#f44336", fg="white", command=self.limpar_perdas_db).grid(row=0, column=10, padx=5)
        self.tree_perda = ttk.Treeview(self.f_conteudo, columns=("p","c","v","q","t"), show="headings")
        for col, head in [("p","Produto"),("c","Código"),("v","Valor Unit"),("q","Qtd"),("t","Valor Perda")]:
            self.tree_perda.heading(col, text=head); self.tree_perda.column(col, anchor="center", width=120)
        self.tree_perda.pack(fill="both", expand=True, padx=10, pady=10); self.tree_perda.bind("<Double-1>", self.editar_qtd_perda)
        self.f_rodape = tk.Frame(self.f_conteudo, bg=bg_cor); self.f_rodape.pack(fill="x", side="bottom", padx=20, pady=10)
        
        # Correção do aviso SyntaxWarning do R$ feito aqui
        self.lbl_total_geral = tk.Label(self.f_rodape, text="CÁLCULO SEMANAL: R$ 0.00", font=("Arial", 14, "bold"), bg=bg_cor, fg="#d32f2f"); self.lbl_total_geral.pack(side="right")
        
        # Botão para exportar o PDF inserido no rodapé ao lado do cálculo
        tk.Button(self.f_rodape, text="📄 SALVAR EM PDF", bg="#E53935", fg="white", font=("Arial", 10, "bold"), command=self.salvar_pdf_perdas).pack(side="left", padx=10)
        
        self.carregar_perdas_db(); self.e_p_nome.focus_set()
        if self.is_dark: self.aplicar_tema_escuro(self.f_conteudo)

    def gravar_perda(self):
        try:
            p, c, v, q = self.e_p_nome.get(), self.e_p_cod.get(), float(self.e_p_val.get().replace(",",".")), int(self.e_p_qtd.get())
            conn = sqlite3.connect("projeto_mercado.db"); cur = conn.cursor(); cur.execute("INSERT INTO perdas (produto, codigo, valor, quantidade, total_perda) VALUES (?,?,?,?,?)", (p, c, v, q, v*q)); conn.commit(); conn.close(); self.tela_perda()
        except: messagebox.showerror("Erro", "Dados inválidos!")

    def carregar_perdas_db(self):
        conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor(); total_g = 0
        for r in c.execute("SELECT produto, codigo, valor, quantidade, total_perda FROM perdas"):
            self.tree_perda.insert("", "end", values=r); total_g += r[4]
        self.lbl_total_geral.config(text=f"CÁLCULO SEMANAL: R$ {total_g:.2f}"); conn.close()

    def editar_qtd_perda(self, event):
        item = self.tree_perda.selection()
        if not item: return
        v = list(self.tree_perda.item(item, 'values'))
        nova_q = simpledialog.askinteger("Editar", "Nova quantidade:", initialvalue=int(v[3]))
        if nova_q is not None:
            conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor()
            c.execute("UPDATE perdas SET quantidade=?, total_perda=? WHERE produto=? AND codigo=?", (nova_q, float(v[2])*nova_q, v[0], v[1]))
            conn.commit(); conn.close(); self.tela_perda()

    def limpar_perdas_db(self):
        if messagebox.askyesno("Limpar", "Apagar relatório?"):
            conn = sqlite3.connect("projeto_mercado.db"); c = conn.cursor(); c.execute("DELETE FROM perdas"); conn.commit(); conn.close(); self.tela_perda()

    def copiar_perdas(self):
        res = ["PRODUTO | CÓD | VAL | QTD | TOTAL"]
        for i in self.tree_perda.get_children(): res.append(" | ".join(map(str, self.tree_perda.item(i, 'values'))))
        self.root.clipboard_clear(); self.root.clipboard_append("\n".join(res)); messagebox.showinfo("OK", "Copiado!")

    def formatar_data(self, event):
        if event.keysym == "BackSpace": return
        t = "".join(filter(str.isdigit, self.ent_d.get())); n = ""
        for i, char in enumerate(t):
            if i == 2 or i == 4: n += "/"
            n += char
        self.ent_d.delete(0, 'end'); self.ent_d.insert(0, n[:10])

    def salvar_pdf_perdas(self):
        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.pdfgen import canvas
        except ImportError:
            messagebox.showerror("Erro", "Biblioteca ReportLab não encontrada!\nInstale rodando: pip install reportlab")
            return
            
        c_p = "relatorio_perdas.pdf"
        cnv = canvas.Canvas(c_p, pagesize=letter)
        cnv.setFont("Helvetica-Bold", 16)
        cnv.drawString(50, 750, "SISTEMA DE GESTÃO DE MERCADO PRO - RELATÓRIO DE PERDAS")
        cnv.setFont("Helvetica", 10)
        cnv.drawString(50, 735, f"Gerado em: {time.strftime('%d/%m/%Y %H:%M:%S')}")
        cnv.line(50, 725, 550, 725)
        
        cnv.setFont("Helvetica-Bold", 10)
        cnv.drawString(50, 705, "Produto")
        cnv.drawString(200, 705, "Código")
        cnv.drawString(300, 705, "Valor Unit")
        cnv.drawString(400, 705, "Qtd")
        cnv.drawString(480, 705, "Total Perda")
        cnv.line(50, 695, 550, 695)
        
        y = 675
        total_geral = 0.0
        cnv.setFont("Helvetica", 10)
        
        conn = sqlite3.connect("projeto_mercado.db")
        c = conn.cursor()
        for r in c.execute("SELECT produto, codigo, valor, quantidade, total_perda FROM perdas"):
            if y < 50:
                cnv.showPage()
                y = 750
                cnv.setFont("Helvetica", 10)
            cnv.drawString(50, y, str(r[0]))
            cnv.drawString(200, y, str(r[1]))
            cnv.drawString(300, y, f"R$ {r[2]:.2f}")
            cnv.drawString(400, y, str(r[3]))
            cnv.drawString(480, y, f"R$ {r[4]:.2f}")
            total_geral += r[4]
            y -= 20
        conn.close()
        
        cnv.line(50, y+10, 550, y+10)
        cnv.setFont("Helvetica-Bold", 12)
        cnv.drawString(350, y, f"CÁLCULO SEMANAL: R$ {total_geral:.2f}")
        cnv.save()
        messagebox.showinfo("Sucesso", f"Relatório salvo com sucesso como '{c_p}'!")

    def toggle_dark(self, event=None):
        self.is_dark = not self.is_dark
        bg_topo = "#1e1e1e" if self.is_dark else "#102027"
        self.f_menu_topo.config(bg=bg_topo); self.f_btns_nav.config(bg=bg_topo); self.lbl_logo.config(bg=bg_topo)
        for b in self.lista_botoes.values(): b.config(bg=bg_topo)
        self.btn_dark.config(text="☀️ MODO CLARO" if self.is_dark else "🌙 MODO ESCURO (F3)"); self.tela_inicial() if self.aba_ativa == "inicio" else self.aplicar_tema_escuro(self.root)

    def aplicar_tema_escuro(self, container):
        bg_color = "#121212" if self.is_dark else "#E3F2FD"; fg_color = "white" if self.is_dark else "black"; bg_entry = "#333333" if self.is_dark else "white"
        if container == self.root: self.root.config(bg=bg_color)
        style = ttk.Style()
        if self.is_dark:
            style.theme_use("clam")
            style.configure("Treeview", background="#2c2c2c", fieldbackground="#2c2c2c", foreground="white")
            style.configure("TNotebook", background="#121212"); style.configure("TNotebook.Tab", background="#333333", foreground="white")
        else:
            style.theme_use("default")
            style.configure("Treeview", background="white", fieldbackground="white", foreground="black")
            style.configure("TNotebook", background="#BBDEFB")
        for w in container.winfo_children():
            if w == self.f_menu_topo: continue
            if isinstance(w, (tk.Frame, tk.Label, tk.PanedWindow)):
                w.config(bg=bg_color)
                if isinstance(w, tk.Label): w.config(fg=fg_color)
                self.aplicar_tema_escuro(w)
            elif isinstance(w, tk.Entry): w.config(bg=bg_entry, fg=fg_color, insertbackground=fg_color)
            elif isinstance(w, tk.Text): w.config(bg=bg_entry, fg=fg_color)
            elif isinstance(w, ttk.Notebook): self.aplicar_tema_escuro(w)

if __name__ == "__main__":
    iniciar_db(); root = tk.Tk(); app = ProjetoControloMercado(root); root.bind("<F3>", app.toggle_dark); root.mainloop()