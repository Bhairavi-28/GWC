print ("Anaya was born in a small village in rural India. Her family, struggling with poverty, placed little value on educating girls. Anaya's mother, Meera, faced regular domestic violence from her father, Ramesh. This harsh environment left a deep mark on Anaya, making her determined to break free from this cycle.\n")

print("Against her father's wishes, Anaya pursued her studies with the help of her supportive grandmother. She excelled in school, often studying by the light of a kerosene lamp after finishing her household chores. At 18, Anaya received a scholarship to study social work in the city. This opportunity was a lifeline, promising a future different from her mother's.\n")

print ("City life was daunting. Anaya faced cultural shock and financial hardships. She lived in a small hostel, working part-time jobs to support herself. Despite these challenges, Anaya's determination never wavered. She witnessed the stark contrast between the lives of urban and rural women, particularly in terms of education and safety.\n")

print ("Graduating with honors, Anaya became a social worker, focusing on domestic violence and women's education. She worked with NGOs, conducting workshops in rural areas to educate women about their rights. Anaya's efforts began to bear fruit as more women sought help and started pursuing education.\n")

print("Anaya's journey wasn't just professional. She found healing in helping others, slowly coming to terms with her own past. Her relationship with her mother improved, as Meera saw the positive changes Anaya was bringing to their community.\n") 

input("Press enter to continue.\n")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

print("Thandi was born in a township in South Africa, where she still lives with her husband and two children. Growing up, Thandi saw her mother working tirelessly to provide for the family, instilling in her a strong sense of duty and resilience.\n")

print("Thandi trained as a nurse, driven by a desire to improve the health conditions in her community. Working in a township clinic, she encountered numerous challenges, from limited resources to a high patient load. However, her compassion and dedication made her a pillar in the community.\n")

print("Thandi's days were long and exhausting. She juggled her demanding job with household responsibilities and raising her children. Her husband, Themba, supportive yet bound by traditional gender roles, often left the child-rearing to Thandi. This imbalance added to her stress, but she remained steadfast.\n")

print("Seeing the health struggles of women in her community, Thandi became an advocate for women's health rights. She organized health camps, providing free check-ups and educating women about reproductive health and family planning. Her efforts garnered respect and recognition, and she began collaborating with national health initiatives.\n")

print("Thandi's journey highlighted the importance of community support. She leaned on her network of fellow nurses and community leaders, finding strength in solidarity. Her work not only improved her community's health but also empowered her to challenge traditional roles and strive for a balanced life.\n")

input("Press enter to continue.\n")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

print("Isabel grew up in a rural village in Honduras, where large families were the norm. Her mother had ten children, and Isabel, as the eldest daughter, took on significant household responsibilities from a young age. Education was secondary to household duties, and Isabel left school at 14.\n")

print("Isabel married young and had her first child at 17. By 28, she had three children. Access to contraception was limited, and reproductive health services were scarce in her village. Isabel's life was a cycle of childcare, household chores, and supporting her husband's agricultural work.\n")

print("Despite these challenges, Isabel's determination to improve her community never waned. She joined a local women's group that educated women about reproductive rights and family planning. Isabel emerged as a leader, organizing workshops and advocating for better health services.\n")

print("Isabel's activism brought significant changes to her village. She collaborated with international NGOs to bring mobile health clinics to rural areas. These clinics provided much-needed services, from prenatal care to contraception. Isabel's efforts reduced the village's high fertility rates and improved women's health outcomes.\n")

print("Through her advocacy work, Isabel found her voice. She balanced her role as a mother with her community work, drawing strength from the women she helped. Isabel's journey inspired other women in her village to seek education and advocate for their rights.\n")

input("Press enter to continue.\n")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

print("Anaya becomes involved in campaigns against domestic violence, inspired by movements like the Save the Girl Child campaign and Beti Bachao Beti Padhao (Save the Daughter, Educate the Daughter.\n")

print("Thandi is influenced by health initiatives such as the National Strategic Plan on Gender-Based Violence and Femicide, and the global #MeToo movement.\n") 

print("Isabel supports movements for reproductive rights and better healthcare access, such as the work done by international NGOs like Planned Parenthood and local initiatives like the Mesoamerican Women’s Health Network.\n")

input("Press enter to continue.\n")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

# This code is written in python
# The pandas library is used for data processing and to read data files
import pandas as pd 
#The matplotlib library is used to plot histograms and scatter plots
import matplotlib.pyplot as plt
# The GWCutilities has functions to help format data printed to the console
import GWCutilities as util

# Read a comma separated values (CSV) files into a variable
# as a pandas DataFrame

# If you wish change which data set you are working with, do that here: 
lwd=pd.read_csv("livwell175.csv")

# List of the countries you are interested in
countries_of_interest = ["India", "Honduras", "South Africa"]

print("**Disclaimer**")
print("Data Accuracy and Limitation")

print("The scatterplot provided illustrates the percentage of women who have experienced physical violence by a partner across three countries—India, Honduras, and South Africa—over various years. While the graph is intended to present a clear visual representation of the data, please be aware of the following limitations:")

print("- Missing Data: Some data points may be missing or incomplete. Consequently, certain years or countries may not be fully represented in the graph. The absence of data could affect the interpretation of trends or comparisons between countries.")
print("Data Sources: The accuracy of the plot relies on the completeness and reliability of the data sources. It is important to consider these factors when drawing conclusions from the visualized information.")

print("Despite these limitations, the scatterplot aims to provide a general overview of domestic violence trends. For a more comprehensive analysis, please refer to the original dataset and supplementary information.")

input("Press enter to see data visualizations.\n")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

print(
    "Anaya’s journey in rural India reflects the broader trends of domestic violence. "
    "Her work in educating women about their rights highlights the ongoing efforts to combat domestic violence in her community."
)

print(
    "Thandi’s experience in South Africa showcases the challenges of domestic violence and health in townships. "
    "Her dedication to women's health in a resource-limited setting underscores the data trends we see in this scatterplot."
)

print(
    "Isabel's life in rural Honduras is emblematic of the struggles with gender-based violence and health issues. "
    "Her role in advocating for better health services mirrors the data trends presented in this plot."
)


print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")
# Domestic Violence
# Create a scatterplot for each country domestic violence
print("Domestic Violence")

print(
"**India:** Domestic violence remains a significant issue, particularly in rural areas where traditional gender roles are deeply entrenched. Efforts to combat this include government initiatives and NGO interventions aimed at educating women about their rights.\n"

"**South Africa:** South Africa faces high rates of domestic violence, a legacy of its socio-economic disparities and history of apartheid. Government programs and grassroots organizations work tirelessly to address and reduce these incidents.\n"

"**Honduras:** In Honduras, domestic violence is prevalent, with many women lacking access to support services. NGOs play a critical role in providing resources and education to women in rural areas.\n")

for country in countries_of_interest:
    country_data = lwd[lwd["country_name"] == country]
    plt.scatter(country_data["year"], country_data["DV_phys_partner_p"], label=country)

# Adds labels and adjusts scatterplot
plt.xlabel('Year')
plt.ylabel('Women who ever experienced physical violence by partner (%)')
plt.title('Domestic Violence')
plt.legend()

# Show the plot
plt.show()

#Prints interpretation of Scatter plot 
print("Close the graph by pressing the 'X' in the top right corner.")
print()

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

# Create a scatterplot for each country sexual violence
print("Sexual Violence")

print(
"**India:** Sexual violence in India is a critical issue, with many cases going unreported due to societal stigma. There are ongoing efforts to provide safe reporting channels and support for survivors.\n"

"**South Africa:** South Africa has one of the highest rates of sexual violence globally. Various initiatives, including the National Strategic Plan on Gender-Based Violence and Femicide, aim to address this crisis.\n"

"**Honduras:** Honduras faces significant challenges with sexual violence, exacerbated by limited legal protections and support systems for survivors. Local and international organizations strive to improve conditions and provide aid.\n"
)

for country in countries_of_interest:
    country_data = lwd[lwd["country_name"] == country]
    plt.scatter(country_data["year"], country_data["DV_sex_partner_p"], label=country)

# Adds labels and adjusts scatterplot
plt.xlabel('Year')
plt.ylabel('Women who ever experienced sexual violence by partner (%)')
plt.title('Sexual Violence')
plt.legend()

# Show the plot
plt.show()

#Prints interpretation of Scatter plot 
print("Close the graph by pressing the 'X' in the top right corner.")
print()

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

# Create a scatterplot for each country health- Infant Mortality Rate 
print("Infant Mortality Rate")

print(
"**India:** India has made progress in reducing infant mortality rates, but challenges remain, particularly in rural regions where healthcare access is limited. Government health programs aim to improve maternal and child health outcomes.\n"

"**South Africa:** In South Africa, infant mortality rates reflect broader health disparities, with township clinics often under-resourced. Efforts to improve healthcare infrastructure and access are ongoing.\n"

"**Honduras:** Honduras experiences high infant mortality rates, particularly in rural areas where healthcare services are scarce. International aid and local initiatives work to provide better maternal and child healthcare.\n"
)

for country in countries_of_interest:
    country_data = lwd[lwd["country_name"] == country]
    plt.scatter(country_data["year"], country_data["HL_IMR"], label=country)

# Adds labels and adjusts scatterplot
plt.xlabel('Year')
plt.ylabel('Infant Mortality Rate (IMR)')
plt.title('Infant Mortality Rate (IMR)')
plt.legend()

# Show the plot
plt.show()

#Prints interpretation of Scatter plot 
print("Close the graph by pressing the 'X' in the top right corner.")
print()

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

# Create a scatterplot for each country Reproductive Health and Fertility
print ("Reproductive Health and Fertility")

print(
"**India:** Reproductive health and fertility in India are influenced by socio-economic factors and access to healthcare. Programs like Beti Bachao Beti Padhao aim to improve education and health services for women.\n"

"**South Africa:** South Africa's reproductive health services are challenged by resource limitations, especially in townships. Efforts to expand access to contraception and family planning services are crucial.\n"

"**Honduras:** In Honduras, reproductive health services are limited, particularly in rural areas. NGOs and international organizations focus on providing education and resources to improve women's health outcomes.\n"
)

for country in countries_of_interest:
    country_data = lwd[lwd["country_name"] == country]
    plt.scatter(country_data["year"], country_data["RH_children_born_mean"], label=country)

# Adds labels and adjusts scatterplot
plt.xlabel('Year')
plt.ylabel('Average number of children ever born')
plt.title('Reproductive Health and Fertility')
plt.legend()

# Show the plot
plt.show()

#Prints interpretation of Scatter plot 
print("Close the graph by pressing the 'X' in the top right corner.")
print()

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

# Create a scatterplot for each country Education
print ("Education")

print(
"**India:** Education for women in India has seen significant improvements, but disparities remain, especially in rural areas. Initiatives to promote female education are critical to achieving gender equality.\n"

"**South Africa:** South Africa faces challenges in providing quality education to all, with significant disparities between urban and rural areas. Efforts to improve education infrastructure and access are ongoing.\n"

"**Honduras:** Education in Honduras is often hindered by poverty and limited resources. Programs aimed at increasing school enrollment and retention for girls are vital to their empowerment.\n"
)

for country in countries_of_interest:
    country_data = lwd[lwd["country_name"] == country]
    plt.scatter(country_data["year"], country_data["ED_educ_years_mean"], label=country)

# Adds labels and adjusts scatterplot
plt.xlabel('Year')
plt.ylabel('Female average/median years of schooling')
plt.title('Education')
plt.legend()

# Show the plot
plt.show()

#Prints interpretation of Scatter plot 
print("Close the graph by pressing the 'X' in the top right corner.")
print()

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

# Create a scatterplot for each country Decision Power
print("Decision Power")

print(
"**India:** Women's decision-making power in India is often limited by traditional gender roles and socio-economic factors. Empowerment initiatives focus on increasing women's autonomy and participation in decision-making.\n"

"**South Africa:** In South Africa, women's decision-making power is impacted by socio-economic disparities. Programs that support women's rights and leadership roles are essential for progress.\n"

"**Honduras:** In Honduras, women's decision-making power is constrained by cultural and economic factors. Efforts to empower women through education and advocacy are crucial for enhancing their autonomy.\n" 
)

for country in countries_of_interest:
    country_data = lwd[lwd["country_name"] == country]
    plt.scatter(country_data["year"], country_data["DP_decide_health_p"], label=country)

# Adds labels and adjusts scatterplot
plt.xlabel('Year')
plt.ylabel('Women who have the final say on their healthcare (%)')
plt.title('Decision Power')
plt.legend()

# Show the plot
plt.show()

#Prints interpretation of Scatter plot 
print("Close the graph by pressing the 'X' in the top right corner.")
print()

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

print(
    "**Question I tried to explore** \n"
    "How do women's experiences with domestic violence, fertility, and employment impact their overall well-being in India, South Africa, and Honduras?"
)

print()
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")


print("India, the world's most populous country, is a land of diverse cultures, languages, and traditions. It faces significant socio-economic challenges, including high levels of poverty, especially in rural areas. Women in India often experience gender-based discrimination and violence, with domestic violence being a pervasive issue. Despite these challenges, India has made strides in improving women's education and health through various government initiatives and non-governmental organizations (NGOs). Programs like Beti Bachao Beti Padhao aim to save and educate the girl child, addressing issues of gender disparity and promoting women's empowerment.\n")
print ("Anaya represents the struggle and resilience of women in rural India. Her journey from a small village to the city, overcoming numerous obstacles, is a testament to the changing dynamics for women in India. Her work as a social worker focuses on educating women about their rights and providing support for domestic violence survivors, reflecting the ongoing efforts to improve the status of women in Indian society.\n")

print() 

print("South Africa, known for its diverse cultures and history of apartheid, faces significant socio-economic disparities. Townships, often characterized by poverty and limited resources, highlight the ongoing struggle for equality. Gender-based violence is a critical issue, with high rates of domestic violence and sexual assault affecting many women. The government and various organizations are working to address these issues through initiatives like the National Strategic Plan on Gender-Based Violence and Femicide, aiming to provide better protection and support for women.\n")
print("Thandi's story is deeply rooted in the socio-economic challenges of South Africa. As a nurse in a township clinic, she confronts the realities of limited healthcare resources and the high burden of gender-based violence. Her advocacy for women's health rights and efforts to educate her community on reproductive health are reflective of the broader movements to improve women's conditions in South Africa.\n")

print()

print("Honduras, a Central American country with a high poverty rate, faces significant challenges in providing adequate healthcare and education, especially in rural areas. Women often have limited access to reproductive health services and face high rates of gender-based violence. Efforts by local and international NGOs focus on improving these conditions, advocating for women's rights, and providing much-needed health services to underserved communities.\n")
print("Isabel's life in a rural Honduran village encapsulates the struggles faced by many women in similar settings. Her early marriage and limited access to contraception highlight the reproductive health challenges in the region. Isabel's transformation into a community leader, advocating for better health services and women's rights, mirrors the grassroots movements working to bring about change in Honduras.\n")

print ()

print("These information blocks provide a snapshot of the socio-economic conditions and gender issues in India, South Africa, and Honduras. They set the stage for understanding the personal journeys of Anaya, Thandi, and Isabel, illustrating the broader contexts that shape their lives and struggles. Each character's story is a microcosm of the larger efforts to address gender disparities and improve women's rights in their respective countries.\n")

input()

print("And just like dust still we rise...")
print("Thank you for reading through my project!")