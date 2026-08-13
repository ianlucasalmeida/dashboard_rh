using System;
using System.Collections.Generic;
using System.Threading.Tasks;
using DashboardRH.Domain.Entities;

namespace DashboardRH.Domain.Interfaces;

public interface IColaboradorRepository
{
    Task<Colaborador> ObterPorIdAsync(Guid id);
    Task<Colaborador> ObterPorMatriculaAsync(string matricula);
    Task<IEnumerable<Colaborador>> ObterTodosAtivosAsync();
    Task<IEnumerable<Colaborador>> ObterPorDiretoriaAsync(string diretoria);
    
    Task AdicionarAsync(Colaborador colaborador);
    void Atualizar(Colaborador colaborador);
}