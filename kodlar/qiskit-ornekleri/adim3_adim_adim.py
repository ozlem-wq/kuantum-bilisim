from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(2)
print("başlangıç :", Statevector(qc).data)
qc.h(0)
print("H(0) sonra:", Statevector(qc).data)
qc.cx(0, 1)
print("CX sonra  :", Statevector(qc).data)
