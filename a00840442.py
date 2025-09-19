# ========== 1) Carpeta limpia ==========
cd ~
rm -rf ~/titanic
mkdir -p ~/titanic && cd ~/titanic

# ========== 2) venv y activación ==========
sudo apt update
sudo apt install -y python3.12-venv 2>/dev/null || sudo apt install -y python3-venv

python3 -m venv .venv
source .venv/bin/activate

# Verifica que estás en el venv (debe apuntar a .../.venv/...)
which python
which pip

# ========== 3) Librerías dentro del venv ==========
python -m pip install --upgrade pip
python -m pip install pandas matplotlib
# ========== 4) CSV de prueba ==========
cat > titanic.csv <<'CSV'
PassengerId,Survived,Pclass,Name,Sex,Age,SibSp,Parch,Fare,Cabin
1,0,3,"Allen, Mr. William",male,35,0,0,7.25,
2,1,1,"Cumings, Mrs. John Bradley (Florence Briggs Thayer)",female,38,1,0,71.2833,C85
3,1,3,"Heikkinen, Miss. Laina",female,26,0,0,7.925,
CSV
# ========== 5) Script limpio ==========
cat > analisis_titanic.py <<'PY'
import pandas as pd
import matplotlib.pyplot as plt

titanic = pd.read_csv("titanic.csv")

print("shape:", titanic.shape)
print("\nhead():"); print(titanic.head())
print("\nlast rows:"); print(titanic.tail())

print("\ninfo():"); print(titanic.info())
print("\nnunique():"); print(titanic.nunique())

print("\ndescribe (numéricas):"); print(titanic.describe())
print("\ndescribe (objetos):"); print(titanic.describe(include='object'))

print("\nnulls per column:"); print(titanic.isnull().sum())

if 'Pclass' in titanic.columns:
    print("\nPclass.unique():", titanic['Pclass'].unique())

if 'Age' in titanic.columns:
    mean_age = titanic['Age'].mean()
    median_age = titanic['Age'].median()
    mode_age = titanic['Age'].mode()
    print(f"\nMean_age: {mean_age}")
    print(f"Median_age: {median_age}")
    print(f"Mode_age: {list(mode_age.values)}")

if 'Cabin' in titanic.columns:
    print("\nCabin.value_counts():")
    print(titanic['Cabin'].value_counts())
if 'Sex' in titanic.columns:
    print("\nSex.value_counts():")
    print(titanic['Sex'].value_counts())

if all(c in titanic.columns for c in ['SibSp', 'Parch']):
    titanic['FamilySize'] = titanic['SibSp'] + titanic['Parch'] + 1
    print("\nFamilySize.value_counts():")
    print(titanic['FamilySize'].value_counts())

if all(c in titanic.columns for c in ['Survived', 'Pclass', 'Fare']):
    no_survive = titanic[titanic['Survived'] == 0]
    print("\nMean Fare by Pclass (not survived):")
    print(no_survive.groupby('Pclass')['Fare'].mean())

if 'Age' in titanic.columns:
    ordenados_por_edad = titanic.sort_values(by='Age', ascending=True)
    print("\nFilas ordenadas por Age (primeras 5):")
    print(ordenados_por_edad.head())

if 'Age' in titanic.columns:
    plt.figure()
    titanic['Age'].dropna().hist(bins=30)
    plt.title("Distribución de edades")
    plt.xlabel("Edad")
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    plt.savefig("edad_hist.png")
    print("\nSe guardó la gráfica: edad_hist.png")
PY
# ========== 6) Ejecutar ==========
python analisis_titanic.py

# (WSL) Abrir carpeta en Windows para ver la imagen:
explorer.exe .
pwd
ls -la
echo "$VIRTUAL_ENV"
which python
which pip
python -V
pip -V
