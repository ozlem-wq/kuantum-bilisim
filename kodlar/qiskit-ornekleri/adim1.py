from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(1)      # 1 kübitlik devre, başlangıç |0>
print(Statevector(qc).data) # [1, 0]

qc.x(0)                     # X kapısı: 0 <-> 1
print(Statevector(qc).data) # [0, 1]

qc.h(0)                     # Hadamard
print(Statevector(qc).data)
print(qc.draw('text'))
