#Import necessary libraries
from typing import List
from pathlib import Path
import pandas as pd

#Input values
path = Path("pokemon.csv")
df: pd.DataFrame = pd.read_csv(path)

#Function for indivdual Pokemon
def pokemon_info(e: str) -> str:
    output: str = f"Name: {e} \n"
    filtered_row: pd.DataFrame = df.loc[df['name'] == e]

    for col in filtered_row:
        if "against_" in col:
            pass
        else:
            output += f"{col.title()}: {filtered_row[col].values[0]} \n"
    return output

#Function for pokemon type
def group_info(e: str) -> pd.DataFrame:
    desired_attr: List[str] = ['name', 'pokedex_number','abilities', 'generation', 'type1', 'type2']
   
    filtered_df1: pd.DataFrame = df[ df['type1'] == e]
    filtered_df2: pd.DataFrame = df[ df['type2'] == e]

    df1: pd.DataFrame = filtered_df1.sort_values(by='name').loc[:, desired_attr].set_index('pokedex_number')
    df2: pd.DataFrame = filtered_df2.sort_values(by='name').loc[:, desired_attr].set_index('pokedex_number')

    output: pd.DataFrame = pd.concat([df1, df2])
    return output.drop_duplicates()

#Main function that will run everything
def main() -> None:
    user_choice: str = input("Search by type or indivdual pokemon (type/pokemon): ").lower()

    if user_choice == "type":
        chosen_type: str = input("What Pokemon type would you like information on? ").lower()
        if chosen_type in df['type1'].values:
            print("\nThis value exists in Dataframe")
            print(group_info(chosen_type))
        else:
            print("\nThis value does not exists in Dataframe")

    elif user_choice == "pokemon":
        chosen_pokemon: str = input("What Pokemon do you want information on? ").lower().title()
        if chosen_pokemon in df['name'].values:
            print("\nThis value exists in Dataframe")
            print(pokemon_info(chosen_pokemon)) 
        else:
            print("\nThis value does not exists in Dataframe")
    else:
        print("Not a valid selection. Please try again.")

if __name__ == "__main__":
    main()