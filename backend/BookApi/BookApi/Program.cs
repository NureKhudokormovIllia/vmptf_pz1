var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/api/books", () => new[]
{
    new { Id = 1, Title = "Тіні забутих предків", Author = "Михайло Коцюбинський", Year = 1911 },
    new { Id = 2, Title = "Кобзар", Author = "Тарас Шевченко", Year = 1840 },
    new { Id = 3, Title = "Тигролови", Author = "Іван Багряний", Year = 1944 }
});

app.Run();