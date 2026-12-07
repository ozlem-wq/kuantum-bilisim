from qiskit.quantum_info import Statevector

def ket(qc):
    """Devrenin durum vektörünü |..> biçiminde yazar. Qiskit sırası: en sağdaki bit = kübit 0."""
    sv = Statevector(qc)
    n = qc.num_qubits
    parcalar = []
    for i, a in enumerate(sv.data):
        if abs(a) > 1e-9:
            a = a.real if abs(a.imag) < 1e-9 else a
            parcalar.append(f"({a:.4f})|{i:0{n}b}>")
    return " + ".join(parcalar)
