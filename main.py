#Import necessary libraries
from typing import List
from pathlib import Path
import pandas as pd
import sys

#Input values
path = Path("pokemon.csv")
df: pd.DataFrame = pd.read_csv(path)

#Function for indivdual Pokemon
def pokemon_info(pokemon_name: str) -> str:
    """
    Gathers indivdual Pokemon information by searching the CSV by name.
    """
    output: str = f"Name: {pokemon_name} \n"
    filtered_row: pd.DataFrame = df.loc[df['name'] == pokemon_name]

    for col in filtered_row:
        if "against_" in col:
            pass
        else:
            output += f"{col.title()}: {filtered_row[col].values[0]} \n"
    return output

#Function for pokemon type
def group_info(pokemon_type: str) -> pd.DataFrame:
    """
    Gathers Pokemon information by type.

    """
    desired_attr: List[str] = ['name', 'pokedex_number','abilities', 'generation', 'type1', 'type2']
   
    filtered_df1: pd.DataFrame = df[ df['type1'] == pokemon_type]
    filtered_df2: pd.DataFrame = df[ df['type2'] == pokemon_type]

    df1: pd.DataFrame = filtered_df1.sort_values(by='name').loc[:, desired_attr].set_index('pokedex_number')
    df2: pd.DataFrame = filtered_df2.sort_values(by='name').loc[:, desired_attr].set_index('pokedex_number')

    output: pd.DataFrame = pd.concat([df1, df2])
    return output.drop_duplicates()

def user_input() -> None:
    """
    Obtains user input to make selection.
    """
    while True: 
            print("Pokemon Data Explorer")
            print("=" * 30)
            print("\nSearch by type or indivdual Pokemon: \n [1] Type \n [2] Pokemon \n [3] Exit")
            user_choice: str = input("\nChoice: ")
    
            if user_choice == "1":
                print("\nWhat Pokemon type would you like information on? ")
                chosen_type: str = input("\nChoice: ").lower()
                if chosen_type in df['type1'].values:
                    print("\nThis value exists in Dataframe:")
                    return group_info(chosen_type)
                else:
                    return "\nThis value does not exists in Dataframe"
    
            elif user_choice == "2":
                print("\nWhat Pokemon do you want information on? ")
                chosen_pokemon: str = input("\nChoice: ").lower().title()
                if chosen_pokemon in df['name'].values:
                    print("\nThis value exists in Dataframe:")
                    return pokemon_info(chosen_pokemon)
                else:
                    return "\nThis value does not exists in Dataframe"
            elif user_choice == "3":
                sys.exit()
            else:
                print("Not a valid selection. Please try again.")



#Main function that will run everything
def main() -> None:
   print(user_input())

if __name__ == "__main__":
    main()