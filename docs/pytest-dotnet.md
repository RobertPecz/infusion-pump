# pytest .NET-ből nézve

| NUnit / xUnit, C# | pytest / Python | Mire figyelj |
|---|---|---|
| `[Test]` / `[Fact]` | `test_` kezdetű függvény | Osztály nem kötelező, és kezdetben nem is kell |
| `Assert.That(a, Is.EqualTo(b))` / `Assert.Equal(b, a)` | `assert a == b` | A pytest hiba esetén kiírja mindkét értéket |
| `Assert.Throws<X>(() => ...)` | `with pytest.raises(X):` | A blokkban csak a hibát dobó sor legyen |
| `[TestCase]` / `[Theory]` + `[InlineData]` | `@pytest.mark.parametrize` | Egy dekorátor kapja az összes adatsort listában |
| `[SetUp]` / `[TearDown]`, illetve konstruktor / `Dispose` | fixture `yield` utasítással | A teszt paraméterként kéri el, név szerint |
| `IClassFixture<T>` | fixture `scope="class"` vagy `"module"` | A scope a fixture-nél dől el, nem a tesztosztálynál |
| `[Category]` / `[Trait]` | marker, `pytest -m` | A markert a `pyproject.toml` fájlban regisztráld |
| `private` | `_nev` | Csak megállapodás, a nyelv nem tiltja a hozzáférést |
| property (`State { get; }`) | `@property` | Hívása ugyanaz: `pump.state` |
| `using` | `with` | Ugyanaz a szerep: biztos lezárás |
| `.csproj` + NuGet | `pyproject.toml` + pip | A csomagok a projekt `.venv` mappájába kerülnek |

## Ahol a C#-reflex becsap

- A típusjelölést futáskor semmi sem ellenőrzi. Erre való a `mypy`.
- A `float` a C# `double` típusának felel meg, nem a C# `float` típusának.
- A `nan` és az `inf` furcsán viselkedik összehasonlításkor.
- `0.1 + 0.2 != 0.3`. Tesztben használj `pytest.approx` függvényt.
- Az alapértelmezett paraméter egyszer jön létre: `def f(x=[])` közös listát ad.
