# 03 | DFI Risk-Sharing & Pricing Relief Methodology

## Conceptual Basis
Development Finance Institution (DFI) instruments—such as the International Finance Corporation (IFC) Catalytic First Loss Guarantee (CFLG) structure in Kenya, which pairs IFC and IDA Private Sector Window support with partner lenders targeting roughly an 11:1 leverage ratio—help absorb early credit losses and mobilize local-currency lending to underserved MSMEs.

## Simulation Equations (Illustrative BA Model)
For each synthetic loan $i$:

1. **Baseline Expected Loss ($\text{EL}_{\text{base}, i}$):**
   $$\text{EL}_{\text{base}, i} = \text{Principal}_i \times \text{IsNPL}_i \times \text{LGD}$$

2. **Post-DFI Residual Expected Loss ($\text{EL}_{\text{res}, i}$):**
   $$\text{EL}_{\text{res}, i} = \text{EL}_{\text{base}, i} \times (1 - \text{Eligible}_i \times \text{Coverage})$$

3. **Indicative Rate Relief ($\Delta r_i$):**
   $$\Delta r_i = \min\Big(3.50,\; \text{Eligible}_i \times \text{Coverage} \times \text{LGD} \times \text{PassThrough} \times 100\Big)$$
   where $\text{PassThrough} \in [0, 1]$ represents the share of expected loss buffer savings passed to eligible borrowers, floored at a 9.0% illustrative rate floor in the demo simulator.
