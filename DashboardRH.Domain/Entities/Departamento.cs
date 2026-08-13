using System.Collections.Generic;

namespace DashboardRH.Domain.Entities;

public class Departamento : BaseEntity
{
    public string Nome { get; private set; }
    public string Diretoria { get; private set; }
    
    // Navegação do Entity Framework
    private readonly List<Colaborador> _colaboradores = new();
    public IReadOnlyCollection<Colaborador> Colaboradores => _colaboradores.AsReadOnly();

    protected Departamento() { } // Construtor vazio para o EF Core

    public Departamento(string nome, string diretoria)
    {
        Nome = nome;
        Diretoria = diretoria;
    }

    public void AtualizarDetalhes(string nome, string diretoria)
    {
        Nome = nome;
        Diretoria = diretoria;
        AtualizarDataModificacao();
    }
}