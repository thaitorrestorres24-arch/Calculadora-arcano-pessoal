import streamlit as st

st.title("Descubra seu Arcano Pessoal")

data = st.number_input("Digite sua data de aniversário: ", min_value=1, max_value=31, step=1)
mes = st.number_input("Digite seu mês de aniversario: ", min_value=1, max_value=12, step=1)
ano = st.number_input("Digite seu ano de aniversario: ", min_value=1900, max_value=2026, value = 2000, step=1)

classificacao = {
    1: "Seu arcano pessoal é: O Mago. \nVocê é uma pessoa criativa, curiosa e comunicativa, com facilidade para improvisar e começar projetos, mas pode dispersar energia ou manipular situações.",
    2 : "Seu arcano pessoal é: A Sacerdotisa. \nVocê é uma pessoa reservada, observadora e intuitiva, que pensa antes de falar, podendo se fechar demais ou guardar mágoas.",
    3 : "Seu arcano pessoal é: A Imperatriz. \nVocê é uma pessoa acolhedora, expressiva e voltada ao conforto e à estética, mas tende a querer controlar ou proteger quem ama em excesso.",
    4 : "Seu arcano pessoal é: O Imperador. \nVocê é uma pessoa prática, firme e protetora, que gosta de regras e estabilidade, correndo o risco de ser rígida ou teimosa.",
    5 : "Seu arcano pessoal é: O Papa. \nVocê é uma pessoa conselheira, ética e leal aos seus princípios, mas pode soar moralista ou resistente a ideias fora do padrão.",
    6 : "Seu arcano pessoal é: Os Enamorados. \nVocê é uma pessoa afetuosa, sociável e diplomática, que valoriza parcerias, embora sofra com indecisões e medo de desagradar.",
    7 : "Seu arcano pessoal é: O Carro. \nVocê é uma pessoa determinada, competitiva e direta, que resolve problemas rápido, mas pode pecar pela impaciência e impulsividade.",
    8 : "Seu arcano pessoal é: A Justiça. \nVocê é uma pessoa racional, sincera e exigente consigo e com os outros, correndo o risco de julgar com frieza ou perfeccionismo.",
    9 : "Seu arcano pessoal é: O Eremita. \nVocê é uma  pessoa independente, reflexiva e profunda, que preza seu espaço e aprende na prática, podendo se isolar nos momentos difíceis.",
    10: "Seu arcano pessoal é: A Roda da Fortuna. \nVocê é uma  pessoa adaptável, agitada e cheia de ideias, que lida bem com novidades, mas tende a oscilar de humor ou foco.",
    11: "Seu arcano pessoal é: A Força. \nVocê é uma pessoa corajosa, magnética e resiliente, que enfrenta crises de cabeça erguida, embora possa esconder fragilidades por orgulho.",
    12: "Seu arcano pessoal é: O Enforcado. \nVocê é uma pessoa empática, sensível e desapegada de padrões comuns, mas corre o risco de se anular pelos outros ou adiar decisões.",
    13: "Seu arcano pessoal é: A Morte. \nVocê é uma pessoa intensa, direta e sem meias-palavras, que desapega do que não serve mais, mas pode cortar laços de forma brusca.",
    14: "Seu arcano pessoal é: A Temperança. \nVocê é uma pessoa calma, conciliadora e paciente, que sabe ouvir e mediar conflitos, embora às vezes evite posicionamentos firmes.",
    15: "Seu arcano pessoal é: O Diabo. \nVocê é uma pessoa magnética, ambiciosa e intensa em seus desejos, com grande força de realização, mas propensa a apegos e ciúmes.",
    16: "Seu arcano pessoal é: A Torre. \nVocê é uma  pessoa autêntica, inquieta e avessa a falsidades, que rompe padrões estagnados, mas pode agir de modo explosivo sob pressão.",
    17: "Seu arcano pessoal é: A Estrela. \nVocê é uma pessoa otimista, generosa e inspiradora, que confia no futuro, embora às vezes idealize pessoas e situações.",
    18: "Seu arcano pessoal é: A Lua. \nVocê é uma pessoa imaginativa, empática e ligada ao mundo emocional e artístico, mas sujeita a inseguranças e oscilações de ânimo.",
    19: "Seu arcano pessoal é: O Sol. \nVocê é uma pessoa expansiva, alegre e transparente, que contagia o ambiente e gosta de clareza, podendo buscar aprovação externa.",
    20: "Seu arcano pessoal é: O Julgamento. \nVocê é uma pessoa perceptiva, vocacionada e crítica, com forte senso de propósito, mas que tende a se cobrar demais pelo passado.",
    21: "Seu arcano pessoal é: O Mundo. \nVocê é uma  pessoa versátil, aberta ao novo e realizadora, que conecta pessoas e ideias, correndo o risco de querer abraçar tudo ao mesmo tempo.",
    22: "Seu arcano pessoal é: O Louco. \nVocê é uma pessoa espontânea, livre e original, que aprende vivendo sem medo de errar, mas pode evitar compromissos e rotinas rígidas.",

}

if st.button("Calcular"):
   ult_dig = data % 10
   pri_dig = data // 10
   dat_soma = ult_dig + pri_dig

   d1 = ano // 1000
   d2 = (ano // 100) % 10
   d3 = (ano // 10) % 10
   d4 = ano % 10

   ano_soma = d1 + d2 + d3 + d4

   total = dat_soma + mes + ano_soma

   if total > 22:
    dig_ult = total % 10
    dig_pri = total // 10
    numero_arcano = dig_ult + dig_pri

   else:
    numero_arcano = total

   resultado_final = classificacao.get(numero_arcano, "Classificação Inválida")

   st.success(f"O número do seu arcano é: {numero_arcano}. {resultado_final}")



