from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from yardimci import ket

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
print(qc.draw('text'))
print(Statevector(qc).data)
print(ket(qc))
