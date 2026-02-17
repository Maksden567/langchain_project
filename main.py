from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

def main():
    print("Hello from langchain-project!")
    information = "Volodymyr Oleksandrovych Zelenskyy[a] (born 25 January 1978) is a Ukrainian politician and former entertainer who has served as the sixth president of Ukraine since 2019. He took office five years after the start of the Russo-Ukrainian War with Russia's annexation of Crimea and invasion of the Donbas, and has continued to serve during the full-scale Russian invasion of Ukraine, which has been ongoing since February 2022. Born in Kryvyi Rih into a Russian-speaking Jewish family, Zelenskyy obtained a law degree at the city's Institute of Economics; he never practiced, however, instead pursuing a career in comedy and entertainment. Zelenskyy co-created the production company Kvartal 95, which produced films, cartoons, and TV shows including the TV series Servant of the People, in which he played a fictional Ukrainian president. The series aired from 2015 to 2019 and was immensely popular. A political party with the same name as the TV show was created in March 2018 by employees of Kvartal 95. Zelenskyy announced his candidacy in the 2019 presidential election on the evening of 31 December 2018, alongside the New Year's Eve address of then-president Petro Poroshenko on the TV channel 1+1. A political outsider, Zelenskyy positioned himself as an anti-establishment and anti-corruption figure, and had already become one of the frontrunners in opinion polls for the election months before he formally declared his candidacy. He won the election with 73.23 percent of the vote in the second round, defeating Poroshenko in the biggest landslide in the history of Ukrainian presidential elections. As president, Zelenskyy has been a proponent of e-government and of unity between the Ukrainian- and Russian-speaking parts of the country's population.[4]: 11–13  He makes extensive use of social media, particularly Instagram.[4]: 7–10  His party won a landslide victory in the snap legislative election held shortly after his inauguration as president. During the first two years of his administration, Zelenskyy oversaw the lifting of legal immunity for members of parliament (the Verkhovna Rada),[5] the country's response to the COVID-19 pandemic and subsequent economic recession, and some limited progress in tackling corruption in Ukraine.[6][7][8] A poll in May 2021 by the Rating Group gave Zelenskyy the highest trust rating out of all Ukrainian presidents, and ranked him as the second-best president after Leonid Kuchma.[9][10] During his presidential campaign, Zelenskyy promised to end Ukraine's protracted conflict with Russia, and he has attempted to engage in dialogue with Russian president Vladimir Putin.[11] His administration faced an escalation of tensions with Russia in 2021, culminating in Russia's full-scale invasion of Ukraine in February 2022. Zelenskyy's strategy during the Russian military buildup was to calm the Ukrainian populace and assure the international community that Ukraine was not seeking to retaliate.[12] He initially distanced himself from warnings of an imminent war, while also calling for security guarantees and military support from NATO to 'withstand' the threat.[13] When Russia launched its full-scale invasion, Zelenskyy remained in Kyiv, declining international offers to evacuate him from the capital under attack; he declared martial law across Ukraine and a general mobilization of the armed forces.[14][15] Zelenskyy was named the Time Person of the Year for 2022.[16][17][10][18] He has frequently visited frontline and newly liberated areas.[19][20][21][22][23][24] Zelenskyy's term was originally scheduled to end in May 2024, but the ongoing Russian invasion and the resulting ongoing martial law prevented the regularly scheduled presidential election from being conducted. He is expected to remain president for the duration of the Russo-Ukrainian War.[25] Due to this extension of his term, Zelenskyy is the second-longest serving president in Ukrainian history, after only Kuchma."
    model = ChatGoogleGenerativeAI(
        model="gemini-3-pro-preview",
        temperature=0,  # Gemini 3.0+ defaults to 1.0
        max_tokens=None,
        timeout=None,
        max_retries=2,
    # other params...
)
    short_template= """Given the information {information} about person. I want create 1. Summarize the following information in 3 sentences. 2.Add two interesting facts about it"""
    short_prompt_template = PromptTemplate(input_variables=["information"], template=short_template)
    chain = short_prompt_template | model
    response = chain.invoke(input={"information": information})
    print(response.content[0]["text"])

if __name__ == "__main__":
    main()
