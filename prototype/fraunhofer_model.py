#!/usr/bin/env python3
"""
FRAUNHOFER QUBIT — modelo numérico próprio (Ciclo 3, pesquisa quântica).
=======================================================================

Implementação original, sem texto copiado de artigo: a física é a padrão
(junção Josephson balística + média de Fraunhofer sobre a janela de fase),
mas o código, a decomposição de Fourier, a diagonalização na base de carga
e as medições de anharmonicidade / dispersão de carga são nossos.

Modelo
------
1. Potencial de uma junção balística de canal único, transparência tau:
       E(phi)/E_J = -sqrt(1 - tau * sin^2(phi/2))
   tau -> 0 recupera o transmon (-E_J cos phi); tau = 1 dá -E_J|cos(phi/2)|.

2. Interferência de Fraunhofer: o fluxo através da junção larga média o
   potencial sobre uma janela de fase w = 2*pi*Phi/Phi0. Cada harmónico
   cos(k*phi) é atenuado por sinc(k*Phi/Phi0):
       A_k(Phi) = E_J * c_k(tau) * sinc(k * Phi/Phi0)

3. Níveis: Hamiltoniano na base de carga
       H = 4 E_C (n - ng)^2 delta_nm - sum_k (A_k/2)(delta_m,n+k + delta_m,n-k)
   diagonalizado numa base truncada. Anharmonicidade:
       alpha = (E2 - E1) - (E1 - E0)     [GHz]

Mede-se: alpha vs fluxo, dispersão de carga vs fluxo (protecção contra ruído
de carga) e convergência com o tamanho da base.

Convenções: energias em GHz; E_C e E_J em GHz; Phi em unidades de Phi0.
"""
import numpy as np

__all__ = ["ballistic_potential", "fourier_harmonics", "levels", "alpha",
           "charge_dispersion", "alpha_vs_flux"]


def ballistic_potential(phi, tau):
    """Potencial normalizado E(phi)/E_J da junção balística de canal único."""
    return -np.sqrt(1.0 - tau * np.sin(phi / 2.0) ** 2)


def fourier_harmonics(tau, m_max=40, n_grid=4096):
    """Coeficientes c_k de E(phi)/E_J = -sum_k c_k cos(k phi).

    Integração direta (sem ambiguidade de sinal de FFT):
        c_k = -(1/pi) * integral_{-pi}^{pi} E(phi) cos(k phi) dphi
    """
    phi = np.linspace(-np.pi, np.pi, n_grid, endpoint=False)
    e = ballistic_potential(phi, tau)
    out = np.zeros(m_max + 1)
    for k in range(1, m_max + 1):
        out[k] = -(1.0 / np.pi) * np.trapezoid(e * np.cos(k * phi), phi)
    return out


def levels(tau, flux, EJ_EC=50.0, EC=0.2, ng=0.0, n_basis=30, m_max=40,
           normalize=False):
    """Primeiros três níveis (GHz) e anharmonicidade (GHz)."""
    if flux >= 1.0:
        raise ValueError("flux >= 1 Phi0: sinc(k*Phi/Phi0) = 0 para k>=1, "
                         "potencial plano — anharmonicidade indefinida (par.12)")
    c = fourier_harmonics(tau, m_max=m_max)
    EJ = EJ_EC * EC
    # normalize=True: E_J fixado ao PRIMEIRO harmonico, para comparar
    # transparencias diferentes com a mesma energia de juncao efetiva
    c1 = c[1] if normalize else 1.0
    A = np.array([c[k] / c1 * np.sinc(k * flux) for k in range(1, m_max + 1)])

    n = np.arange(-n_basis, n_basis + 1)
    dim = len(n)
    H = np.zeros((dim, dim))
    H[np.diag_indices(dim)] = 4.0 * EC * (n - ng) ** 2
    for k, ak in enumerate(A, start=1):
        if ak == 0.0:
            continue
        idx = np.arange(dim - k)
        H[idx, idx + k] -= EJ * ak / 2.0
        H[idx + k, idx] -= EJ * ak / 2.0
    ev = np.linalg.eigvalsh(H)
    e0, e1, e2 = ev[0], ev[1], ev[2]
    return {"E0": float(e0), "E1": float(e1), "E2": float(e2),
            "alpha": float((e2 - e1) - (e1 - e0))}


def alpha(tau, flux, **kw):
    return levels(tau, flux, **kw)["alpha"]


def charge_dispersion(tau, flux, ng_points=21, **kw):
    """Dispersão de carga: max-min de E1 ao variar ng em [0, 0.5]."""
    ng = np.linspace(0.0, 0.5, ng_points)
    e1 = np.array([levels(tau, flux, ng=g, **kw)["E1"] for g in ng])
    return float(e1.max() - e1.min())


def alpha_vs_flux(tau, fluxes=None, **kw):
    if fluxes is None:
        fluxes = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    return [(f, alpha(tau, f, **kw)) for f in fluxes]


if __name__ == "__main__":
    print("FRAUNHOFER QUBIT — modelo próprio (E_J/E_C = 50, E_C = 0.2 GHz)")
    for tau in (0.01, 0.5, 1.0):
        print("\ntau = %.2f" % tau)
        for f, a in alpha_vs_flux(tau):
            print("  Phi/Phi0 = %.1f  alpha = %+.4f GHz" % (f, a))
    print("\ndispersao de carga (tau=1):")
    for f in (0.0, 0.3, 0.5, 0.7):
        print("  Phi/Phi0 = %.1f  disp = %.3e GHz"
              % (f, charge_dispersion(1.0, f)))
