using System;

namespace DashboardRH.Domain.Entities;

public class Colaborador : BaseEntity
{
    public string Matricula { get; private set; }
    public string NomeCompleto { get; private set; }
    public string Cargo { get; private set; }
    public string Senioridade { get; private set; } // Junior, Pleno, Senior, Gestao
    public decimal CustoFolha { get; private set; }
    public bool Ativo { get; private set; }
    public DateTime DataAdmissao { get; private set; }
    public DateTime? DataDesligamento { get; private set; }

    public Guid DepartamentoId { get; private set; }
    public Departamento Departamento { get; private set; }

    protected Colaborador() { } // Construtor vazio para o EF Core

    public Colaborador(string matricula, string nomeCompleto, string cargo, string senioridade, decimal custoFolha, Guid departamentoId, DateTime dataAdmissao)
    {
        Matricula = matricula;
        NomeCompleto = nomeCompleto;
        Cargo = cargo;
        Senioridade = senioridade;
        CustoFolha = custoFolha;
        DepartamentoId = departamentoId;
        DataAdmissao = dataAdmissao;
        Ativo = true;
    }

    public void RegistrarDesligamento(DateTime dataDesligamento)
    {
        if (!Ativo) throw new InvalidOperationException("Colaborador já está inativo.");
        
        DataDesligamento = dataDesligamento;
        Ativo = false;
        AtualizarDataModificacao();
    }
}