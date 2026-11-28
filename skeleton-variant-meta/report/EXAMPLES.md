# The skeleton/variant meta: example solves

26 Nov 2026

Example solves using the meta from [Advanced DR Bounding](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0), using a computer implementation of the meta. The goal is 12/13/14 moves to leave-slice for a 0-2qt/3qt/4qt DR.

Every scramble is a DR on U/D, generated using JTuu's [subset generator](https://jtuu.be/subsets.html). For each corner case, the scrambles are given from easiest to hardest: by the skeleton on which the solver first finds its shortest solution.

For each scramble:
 - Check up to 8 skeletons, ordered by the length of their shortest HTR, the extensions to extra qt after all the others.
 - Include extensions to extra qt
   - Include extensions using null insertions such as U U'
   - Never a null insertion directly before or after a quarter turn

Any solutions that use a different skeleton are listed as "hard to find"

For each skeleton:
 - Check all approaches to 2qt that use <= 1 extra move
 - Check all variants whose lower bound is <= spare moves
 - Show any successes and some near-misses

## How to read an example

```
Skeleton #8 based on corner solution D B2 D L2 U R2 B2 U. L=7, 5 spare moves. HH corners on normal, HH corners on inverse.

- (U') U
    - After L2 B2 L2 F2, 1qt edges will be RD (good) and FH (good): +0+3+2(+0)
        - L2 B2 L2 F2 U' F2 R2 L2 D // no good
- **D B2 D**
    - After R2, 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
        - **R2 U L2 B2 L2 B2 U L2 R2 // 12**
- 5 more near-miss HTRs
    - (U' L2 U)
        - After (F2 R2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 R2 B2 R2 U' B2 U) // no good
    - (U') U'
        - After R2 B2 R2 U2 B2, 1qt edges will be RD (good) and FD (good): +0+4+0(+1)
            - R2 B2 R2 U2 B2 U' B2 U' // no good
    - D (D')
        - After (B2 L2 B2 L2), 1qt edges will be FD (good) and RH (good): +0+3+2(+0)
            - (B2 L2 B2 L2 U' F2 R2 L2 D) // no good
    - D (D)
        - After (F2 L2 B2 U2 L2), 1qt edges will be FD (good) and RD (good): +0+4+0(+1)
            - (F2 L2 B2 U2 L2 U' L2 U') // no good
    - D B2 D
        - After L2, 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - L2 U B2 L2 B2 L2 U' // no good
```

**Skeleton #n based on corner solution ...** a corners-only solution, written for the normal scramble; L is the length of its skeleton, the solution with any corner swap taken out. Variants are searched in both directions, with a possible U/D pre-move.
  - **(U') ... U**: the approach to 2qt. Up to one extra move is allowed.
    - **After ...** setup to a 2qt trigger and the full penalty's lower bound
      - **X2 U Y2 D ...** the rest of the within-goal solution, or the near-miss approach to HTR

**N more near-miss HTRs** the near misses of the skeleton's other approaches, one per approach (collapsed in the app)

## 2c4

### 2c4, scramble 1

`R' U' F R D2 L B' R' D L' R2 U2 B2 D2 F2 D R2 U' L2 D2 B' U2 F R' U' F`

2c4 4e, goal 14.

Skeleton #1 based on corner solution D B2 U' R2 U L2 D' F2 R2 U2. L=9, 5 spare moves. FV corners on normal, HH corners on inverse.

- D B2 U'
    - After B2 R2, 1qt edges will be FD (bad) and RV (good): +0+1+1(+3)
        - B2 R2 U' R2 F2 D // no good
- **D (U2 B2 D')**
    - After (B2), 1qt edges will be FH (bad) and RH (good): +0+0+2(+3)
        - **(B2 U F2 R2 L2 D' R2 F2 L2 F2) // 14**
- 21 more near-miss HTRs
    - (F2 U2 B2 U R2 U')
        - After (R2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (R2 U2 R2 U R2 U) // no good
    - (U2 B2 U' F2 L2 U')
        - After (F2), 1qt edges will be RV (bad) and FH (good): +1+0+1(+3)
            - (F2 U R2 F2 U) // no good
    - (U2 B2 U' L2 U)
        - After (L2), 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - (L2 U' L2 F2 R2 F2 U) // no good
    - (U2 B2 U' R2 U)
        - After (F2 R2 L2), 1qt edges will be RH (good) and FV (bad): +0+2+0(+3)
            - (F2 R2 L2 U' L2 U) // no good
    - (U2 F2 D' F2 L2 D')
        - After (F2 L2 F2 B2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (F2 L2 F2 B2 U' F2 U) // no good
    - (U2 F2 D' F2 R2 U')
        - After (R2), 1qt edges will be RV (bad) and FH (good): +1+0+1(+3)
            - (R2 U L2 F2 D') // no good
    - (U2 L2 B2 U B2 D')
        - After (R2), 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - (R2 U L2 U) // no good
    - (U2 L2 B2 U F2 D')
        - After (R2 B2), 1qt edges will be RH (good) and FV (bad): +1+1+0(+3)
            - (R2 B2 U' B2 U) // no good
    - (U2 R2 F2 D F2 U')
        - After (R2), 1qt edges will be RD (bad) and FH (good): +1+0+0(+3)
            - (R2 U B2 U') // no good
    - D (F2 U2 B2 D')
        - After (B2 U2 F2), 1qt edges will be FD (good) and RH (good): +1+2+2(+0)
            - (B2 U2 F2 U' F2 R2 L2 D') // no good
    - D (F2 U2 B2 D)
        - After (B2), 1qt edges will be FD (good) and RH (good), fr=1: +1+0+2(+2)
            - (B2 U F2 R2 L2 D) // no good
    - D (U2 B2 D')
        - After (F2 U2 L2 F2 L2), 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - (F2 U2 L2 F2 L2 U F2 U') // no good
    - D (U2 B2 D)
        - After (R2 U2 B2 U2 B2 R2), 1qt edges will be FD (good) and RH (good): +0+5+0(+0)
            - (R2 U2 B2 U2 B2 R2 U B2 U') // no good
    - D (U2 F2 U')
        - After (R2 B2), 1qt edges will be FD (good) and RD (good): +0+1+3(+1)
            - (R2 B2 U' L2 F2 R2 L2 D') // no good
    - D (U2 L2 B2 D')
        - After (L2 F2 R2 U2 B2), 1qt edges will be FD (good) and RH (good): +1+4+0(+0)
            - (L2 F2 R2 U2 B2 U L2 U') // no good
    - D (U2 L2 B2 D)
        - After (B2 R2 F2 L2 B2), 1qt edges will be FD (good) and RH (good): +1+4+0(+0)
            - (B2 R2 F2 L2 B2 U' L2 U) // no good
    - D F2 D
        - After R2 U2 F2 L2, 1qt edges will be FH (bad) and RH (good), fr=1: +0+3+0(+2)
            - R2 U2 F2 L2 U F2 U // no good
    - D F2 D'
        - After R2 F2 B2, 1qt edges will be FV (good) and RH (good): +0+2+2(+0)
            - R2 F2 B2 U F2 R2 L2 D' // no good
    - D R2 B2 U
        - After L2 F2, 1qt edges will be FV (good) and RH (good): +1+1+2(+0)
            - L2 F2 U F2 R2 L2 D' // no good
    - D R2 B2 U'
        - After F2 U2 R2 B2, 1qt edges will be FV (good) and RH (good), fr=1: +1+3+0(+1)
            - F2 U2 R2 B2 U' L2 U // no good
    - D R2 F2 U
        - After F2 L2, 1qt edges will be FV (good) and RH (good): +1+1+3(+0)
            - F2 L2 U R2 B2 R2 L2 U' // no good

Skeleton #2 based on corner solution D' F2 U B2 D' L2 U' L2 U2 B2. L=10, 4 spare moves. DD corners on normal, HH corners on inverse.

- D' B2 D
    - After R2 F2 R2 B2 R2, 1qt edges will be FV (good) and RD (good): +0+4+0(+0)
        - R2 F2 R2 B2 R2 U' F2 U // no good
- 22 more near-miss HTRs
    - (B2 U2 B2 L2 U' L2 U')
        - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - (L2 U L2 F2 B2 D') // no good
    - (B2 U2 L2 U L2 F2 U')
        - After (R2 F2), 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - (R2 F2 U' F2 L2 D') // no good
    - (B2 U2 R2 D B2 U)
        - After (F2 R2 F2 L2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 R2 F2 L2 U F2 U') // no good
    - (F2 U2 L2 D B2 U)
        - After (B2), 1qt edges will be RH (good) and FH (good): +0+0+1(+0)
            - (B2 U' B2 R2 U') // no good
    - (F2 U2 R2 U F2 U)
        - After (L2), 1qt edges will be RD (bad) and FH (good): +0+0+1(+3)
            - (L2 U' F2 R2 D) // no good
    - (F2 U2 R2 U L2 B2 U')
        - After (B2 R2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (B2 R2 U' R2 U') // no good
    - (F2 U2 R2 U R2 B2 U')
        - After (B2 R2), 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - (B2 R2 U' R2 B2 U') // no good
    - (L2 U2 L2 B2 U' B2 D')
        - After (L2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (L2 U2 R2 U R2 U') // no good
    - (L2 U2 L2 B2 U' B2 D)
        - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - (L2 U R2 U2 R2 U) // no good
    - (R2 U2 B2 D L2 U')
        - After (L2), 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - (L2 U' R2 F2 U2 R2 U) // no good
    - (R2 U2 B2 D R2 U)
        - After (B2 U2 R2 F2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (B2 U2 R2 F2 U L2 U') // no good
    - (U2 L2 U2 F2 D' F2 U)
        - After (F2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - (F2 U' F2 L2 U') // no good
    - (U2 R2 U2 F2 U' F2 U)
        - After (F2 R2), 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - (F2 R2 U F2 L2 D') // no good
    - D' (F2 L2 U2 L2 D)
        - After (F2 U2 L2 B2), 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - (F2 U2 L2 B2 U L2 U) // no good
    - D' (F2 U2 R2 U)
        - After (R2 L2 F2), 1qt edges will be FD (good) and RH (good): +0+2+1(+0)
            - (R2 L2 F2 U F2 R2 D) // no good
    - D' (L2 B2 U2 F2 U')
        - After (B2 U2 R2 L2), 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - (B2 U2 R2 L2 U F2 U) // no good
    - D' (L2 B2 U2 F2 U)
        - After (R2 L2 U2 B2), 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - (R2 L2 U2 B2 U' F2 U) // no good
    - D' (L2 U2 F2 U')
        - After (R2 L2 F2 U2 F2), 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - (R2 L2 F2 U2 F2 U B2 U) // no good
    - D' (U2 R2 U2 F2 U')
        - After (R2 L2 F2), 1qt edges will be FD (good) and RH (good): +1+2+1(+0)
            - (R2 L2 F2 U F2 R2 D) // no good
    - D' B2 D'
        - After F2 R2 B2 U2 L2, 1qt edges will be FV (good) and RD (good): +0+4+0(+0)
            - F2 R2 B2 U2 L2 U F2 U' // no good
    - D' L2 F2 U'
        - After L2, 1qt edges will be FV (good) and RD (good): +1+0+3(+0)
            - L2 U' L2 B2 U2 L2 D' // no good
    - D' R2 F2 U'
        - After B2 L2, 1qt edges will be FV (good) and RD (good): +1+1+2(+0)
            - B2 L2 U' B2 R2 L2 D // no good

Skeleton #3 based on corner solution U2 F2 D' B2 D' L2 U R2 U L2 U2 B2. L=12, 2 spare moves. DD corners on normal, FV corners on inverse.

- On normal: no variants with lower bound small enough.
- (L2 U2 B2 U' R2 U)
    - After (R2 B2), 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
        - (R2 B2 U B2 U) // no good
- 1 more near-miss HTR
    - (L2 U2 F2 D' B2 R2 U')
        - After (R2), 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - (R2 U R2 U) // no good

Skeleton #4 based on corner solution U2 F2 D B2 U F2 U' B2 D F2 L2 U2. L=11, 3 spare moves. FV corners on normal, FV corners on inverse.

- U2 B2 U F2 U
    - After F2, 1qt edges will be FV (good) and RH (good): +0+0+3(+0)
        - F2 U R2 B2 U2 L2 U // no good
- 8 more near-miss HTRs
    - (F2 U2 B2 U' L2 U')
        - After (F2), 1qt edges will be FV (good) and RV (good): +1+0+1(+1)
            - (F2 U R2 F2 U') // no good
    - (U2 B2 U F2 L2 D)
        - After (L2), 1qt edges will be FV (good) and RV (good), fr=1: +1+0+0(+2)
            - (L2 U' F2 U) // no good
    - (U2 B2 U R2 U')
        - After (R2 F2), 1qt edges will be FD (bad) and RV (good), fr=1: +0+1+0(+2)
            - (R2 F2 U' F2 U') // no good
    - (U2 F2 D F2 R2 U)
        - After (R2), 1qt edges will be FD (bad) and RV (good), fr=1: +1+0+0(+2)
            - (R2 U' R2 U) // no good
    - (U2 F2 D L2 D')
        - After (B2 R2 L2), 1qt edges will be FV (good) and RH (good), fr=1: +0+2+0(+1)
            - (B2 R2 L2 U F2 U') // no good
    - (U2 R2 F2 D' B2 U)
        - After (L2 F2), 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - (L2 F2 U L2 U') // no good
    - (U2 R2 F2 D' F2 U)
        - After (L2), 1qt edges will be FH (bad) and RH (good), fr=1: +1+0+0(+2)
            - (L2 U' B2 U') // no good
    - U2 R2 F2 D' R2 U'
        - After F2, 1qt edges will be FD (bad) and RH (good), fr=1: +1+0+0(+2)
            - F2 U F2 U' // no good

Skeleton #5 based on corner solution D F2 U2 R2 D' L2 U' R2 U F2 R2. L=10, 4 spare moves. FD corners on normal, HH corners on inverse.

- D R2 U2 B2 U'
    - After B2 U2 L2 B2 L2, 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
        - B2 U2 L2 B2 L2 U L2 U // no good
- 15 more near-miss HTRs
    - (F2 U B2 U')
        - After (R2), 1qt edges will be RH (good) and FV (bad): +0+0+1(+3)
            - (R2 U R2 F2 U2 B2 U) // no good
    - (F2 U F2 U')
        - After (B2 R2 L2), 1qt edges will be RH (good) and FH (good): +0+2+1(+0)
            - (B2 R2 L2 U L2 F2 U2 F2 D) // no good
    - (F2 U F2 U)
        - After (R2 L2 U2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (R2 L2 U2 B2 U B2 U2 L2 U) // no good
    - (L2 F2 U' R2 U)
        - After (R2 B2), 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - (R2 B2 U R2 F2 U2 B2 U) // no good
    - (R2 F2 U' R2 U)
        - After (R2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - (R2 U L2 F2 U2 F2 D) // no good
    - D (F2 D')
        - After (L2 U2 F2 B2 R2), 1qt edges will be FV (good) and RD (good): +0+4+0(+0)
            - (L2 U2 F2 B2 R2 U B2 U) // no good
    - D (F2 D)
        - After (R2), 1qt edges will be FV (good) and RD (good): +0+0+4(+0)
            - (R2 U F2 B2 R2 U2 L2 D) // no good
    - D (L2 B2 U')
        - After (F2 L2 B2 L2), 1qt edges will be FD (good) and RV (good): +1+3+0(+0)
            - (F2 L2 B2 L2 U' R2 U') // no good
    - D (L2 F2 U')
        - After (R2), 1qt edges will be FD (good) and RV (good): +1+0+3(+0)
            - (R2 U B2 R2 F2 R2 U') // no good
    - D (R2 F2 D')
        - After (B2 R2 B2 L2), 1qt edges will be FD (good) and RV (good): +1+3+0(+0)
            - (B2 R2 B2 L2 U' R2 U') // no good
    - D L2 U2 L2 F2 U
        - After R2, 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - R2 U' L2 F2 L2 B2 U // no good
    - D' B2 U2 B2 L2 U'
        - After R2 B2, 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
            - R2 B2 U F2 R2 U // no good
    - D' B2 U2 B2 R2 D'
        - After B2, 1qt edges will be FD (good) and RD (good): +1+0+2(+1)
            - B2 U' F2 R2 L2 D' // no good
    - D' F2 U2 L2 U
        - After F2 U2 R2 F2 R2, 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - F2 U2 R2 F2 R2 U R2 U // no good
    - D' L2 B2 U2 B2 D'
        - After F2 B2 L2, 1qt edges will be FD (good) and RH (good): +1+2+0(+0)
            - F2 B2 L2 U' B2 U // no good

Skeleton #6 based on corner solution U2 F2 D L2 U2 F2 U L2 D' L2 U F2. L=12, 2 spare moves. FD corners on normal, FV corners on inverse.

- U2 B2 U B2 U2 B2 R2 U'
    - After F2, 1qt edges will be FD (good) and RH (good): +1+0+0(+0)
        - F2 U' L2 U // no good
- 1 more near-miss HTR
    - (F2 U' L2 U)
        - After (R2), 1qt edges will be FV (good) and RH (good): +0+0+0(+0)
            - (R2 U R2 U2 B2 U) // no good

Skeleton #7 based on corner solution D B2 U' R2 U L2 D L2 D U R2 F2. L=11, 3 spare moves. FD corners on normal.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution D B2 U' R2 U L2 D' F2 R2 U D. L=10, 4 spare moves. HH corners on normal.

- (U') D B2 U' L2 D
    - After B2 L2, 1qt edges will be RH (good) and FH (good): +0+1+0(+0)
        - B2 L2 U F2 U' // no good
- Linearly: no variants with lower bound small enough and a move left after HTR.

Optimal is 14. Found 14 on skeleton #1.

### 2c4, scramble 2

`R' U' F L2 F' L D2 L' F2 L' U2 R D2 B2 L2 U F2 D' L' U2 R2 F' U' R' U' F`

2c4 6e, goal 14.

Skeleton #1 based on corner solution D' B2 U' R2 U L2 D F2 R2. L=8, 6 spare moves. FD corners on normal, HH corners on inverse.

- D' B2 U'
    - After F2 L2 B2 L2 F2, 1qt edges will be FD (good) and RD (good): +0+4+1(+1)
        - F2 L2 B2 L2 F2 U F2 L2 D' // no good
- **D (B2 U)**
    - After (F2), 1qt edges will be FD (bad) and RV (good): +0+0+0(+3)
        - **(F2 U R2 U F2 U2 F2 R2 D2 L2) // 13**
    - After (F2), 1qt edges will be FD (bad) and RV (good), fr=1: +0+0+2(+2)
        - **(F2 U' R2 U2 R2 U' R2 D2 B2 L2) // 13**
- **D (B2 U')**
    - After (F2 U2 F2), 1qt edges will be FD (bad) and RV (good), fr=1: +0+2+0(+2)
        - **(F2 U2 F2 U' R2 U R2 D2 B2 L2) // 13**
- **D' (L2 F2 D')**
    - After (B2 R2), 1qt edges will be FD (good) and RV (bad): +1+1+0(+3)
        - **(B2 R2 U R2 U F2 R2 B2 D2 B2) // 14**
- **(B2 D L2 U)**
    - After (B2 R2), 1qt edges will be RH (good) and FH (good): +0+1+0(+0)
        - **(B2 R2 U B2 U' R2 L2 U2) // 12**
- 35 more near-miss HTRs
    - (B2 D B2 R2 D')
        - After (L2 B2 R2 L2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (L2 B2 R2 L2 U' L2 U') // no good
    - (B2 D B2 R2 D)
        - After (R2 L2 U2 R2 B2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (R2 L2 U2 R2 B2 U' F2 U') // no good
    - (B2 D F2 R2 U')
        - After (B2 L2), 1qt edges will be RH (good) and FH (good): +1+1+3(+0)
            - (B2 L2 U' F2 B2 R2 F2 U') // no good
    - (B2 D L2 U')
        - After (R2 U2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+3+2(+0)
            - (R2 U2 B2 R2 U B2 U2 B2 U) // no good
    - (B2 D L2 U)
        - After (B2 R2), 1qt edges will be RH (good) and FH (good): +0+1+4(+0)
            - (B2 R2 U' R2 U2 B2 U2 R2 U) // no good
    - (B2 D R2 U')
        - After (B2 U2 B2), 1qt edges will be RH (good) and FH (good): +0+2+3(+0)
            - (B2 U2 B2 U' B2 U2 L2 F2 D) // no good
    - (B2 D R2 U)
        - After (B2), 1qt edges will be RH (good) and FH (good): +0+0+4(+0)
            - (B2 U R2 B2 R2 U2 R2 U') // no good
    - (F2 U F2 L2 U')
        - After (F2), 1qt edges will be RH (good) and FH (good): +1+0+4(+0)
            - (F2 U' R2 F2 R2 U2 L2 D') // no good
    - (F2 U R2 U')
        - After (F2 R2 B2 U2 R2), 1qt edges will be RH (good) and FH (good): +0+4+1(+0)
            - (F2 R2 B2 U2 R2 U R2 B2 D') // no good
    - (F2 U R2 U)
        - After (F2), 1qt edges will be RH (good) and FH (good): +0+0+4(+0)
            - (F2 U R2 B2 L2 U2 L2 U) // no good
    - (L2 B2 D' B2 U')
        - After (R2 L2 B2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (R2 L2 B2 U R2 U') // no good
    - (L2 F2 U' B2 U')
        - After (B2 L2), 1qt edges will be RV (bad) and FH (good): +1+1+1(+3)
            - (B2 L2 U' L2 F2 D') // no good
    - (L2 F2 U' F2 D')
        - After (B2 R2), 1qt edges will be RV (bad) and FH (good): +1+1+0(+3)
            - (B2 R2 U' L2 U) // no good
    - (L2 F2 U' F2 D)
        - After (R2 B2 R2 U2 F2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (R2 B2 R2 U2 F2 U' R2 U') // no good
    - (R2 B2 D' F2 U')
        - After (F2 L2 F2 R2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (F2 L2 F2 R2 U' R2 U') // no good
    - (R2 F2 U' F2 D')
        - After (F2), 1qt edges will be RH (good) and FH (good): +1+0+3(+0)
            - (F2 U B2 L2 F2 R2 D') // no good
    - D' (B2 U')
        - After (R2 U2 B2 U2 B2 R2), 1qt edges will be FD (good) and RD (good): +0+5+0(+1)
            - (R2 U2 B2 U2 B2 R2 U R2 U) // no good
    - D' (B2 U)
        - After (B2 U2 R2 B2 R2), 1qt edges will be FD (good) and RD (good): +0+4+0(+1)
            - (B2 U2 R2 B2 R2 U R2 U) // no good
    - D' (F2 D')
        - After (R2 U2 F2 U2 B2 L2), 1qt edges will be FD (good) and RD (good): +0+5+0(+1)
            - (R2 U2 F2 U2 B2 L2 U R2 U) // no good
    - D' (F2 D)
        - After (B2 L2 F2 R2), 1qt edges will be FH (bad) and RD (good): +0+3+0(+3)
            - (B2 L2 F2 R2 U' R2 U') // no good
    - D' (L2 B2 U')
        - After (F2 R2 F2 R2 B2), 1qt edges will be FD (good) and RD (good): +1+4+0(+1)
            - (F2 R2 F2 R2 B2 U' R2 U) // no good
    - D' (L2 B2 U)
        - After (F2 L2 U2 B2), 1qt edges will be FD (good) and RH (good), fr=1: +1+3+0(+2)
            - (F2 L2 U2 B2 U' R2 U) // no good
    - D' (L2 F2 D')
        - After (F2 R2 F2 R2 F2), 1qt edges will be FD (good) and RD (good): +1+4+0(+1)
            - (F2 R2 F2 R2 F2 U' B2 U) // no good
    - D' (L2 F2 D)
        - After (B2 R2 U2 F2), 1qt edges will be FD (good) and RH (good): +1+3+2(+0)
            - (B2 R2 U2 F2 U R2 U2 R2 U) // no good
    - D' (R2 B2 U')
        - After (R2 U2 R2 F2 L2), 1qt edges will be FD (good) and RH (good): +1+4+0(+0)
            - (R2 U2 R2 F2 L2 U' L2 U') // no good
    - D' (R2 F2 D')
        - After (L2), 1qt edges will be FH (bad) and RH (good): +1+0+2(+3)
            - (L2 U' F2 R2 L2 D) // no good
    - D' F2 U'
        - After L2 F2 L2 F2 L2, 1qt edges will be FD (good) and RH (good): +0+4+1(+0)
            - L2 F2 L2 F2 L2 U B2 L2 D // no good
    - D' L2 B2 D
        - After R2 F2 R2 L2 F2, 1qt edges will be FD (good) and RH (good): +1+4+0(+0)
            - R2 F2 R2 L2 F2 U' R2 U // no good
    - D' L2 B2 D'
        - After F2 B2 U2 L2, 1qt edges will be FD (good) and RH (good): +1+3+2(+0)
            - F2 B2 U2 L2 U' B2 R2 L2 D // no good
    - D' L2 F2 D
        - After R2 F2 L2 F2 L2, 1qt edges will be FD (good) and RH (good): +1+4+0(+0)
            - R2 F2 L2 F2 L2 U' L2 U' // no good
    - D' L2 F2 D'
        - After F2 R2 B2 U2 R2, 1qt edges will be FD (good) and RH (good): +1+4+0(+0)
            - F2 R2 B2 U2 R2 U B2 U // no good
    - D' R2 B2 U
        - After L2 B2 L2 B2 L2, 1qt edges will be FD (good) and RD (good): +1+4+0(+1)
            - L2 B2 L2 B2 L2 U' B2 U' // no good
    - D' R2 B2 U'
        - After B2 L2 F2 U2 R2, 1qt edges will be FD (good) and RD (good): +1+4+0(+1)
            - B2 L2 F2 U2 R2 U L2 U' // no good
    - D' R2 F2 U
        - After R2, 1qt edges will be FD (good) and RD (good): +1+0+3(+1)
            - R2 U F2 B2 U2 F2 U' // no good
    - D' R2 F2 U'
        - After R2 U2 R2, 1qt edges will be FD (good) and RD (good): +1+2+2(+1)
            - R2 U2 R2 U' B2 U2 F2 U // no good

Skeleton #2 based on corner solution D F2 U F2 U' R2 D' R2. L=8, 6 spare moves. RD corners on normal, HH corners on inverse.

- D F2 U
    - After F2, 1qt edges will be RH (bad) and FD (good): +0+0+3(+3)
        - F2 U F2 L2 U2 F2 U' // no good
- **D (L2 U)**
    - After (L2 F2), 1qt edges will be FD (good) and RH (good): +0+1+3(+0)
        - **(L2 F2 U B2 L2 U2 F2 D L2 R2 B2) // 14**
- **D (L2 U')**
    - After (B2 U2 L2 F2), 1qt edges will be FD (good) and RH (good): +0+3+1(+0)
        - **(B2 U2 L2 F2 U B2 L2 D' R2 L2 F2) // 14**
- 24 more near-miss HTRs
    - (B2 L2 U' R2 D)
        - After (B2 U2 B2), 1qt edges will be RH (good) and FV (bad): +1+2+0(+3)
            - (B2 U2 B2 U' F2 U) // no good
    - (B2 R2 D' L2 U)
        - After (F2 R2 U2 F2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (F2 R2 U2 F2 U F2 U) // no good
    - (B2 R2 D' R2 U')
        - After (F2), 1qt edges will be RH (good) and FH (good): +1+0+3(+0)
            - (F2 U' F2 U2 L2 B2 D) // no good
    - (B2 R2 D' R2 U)
        - After (R2 F2 U2 L2), 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - (R2 F2 U2 L2 U L2 F2 U) // no good
    - (F2 L2 U' L2 D')
        - After (R2 B2), 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - (R2 B2 U R2 U2 L2 U') // no good
    - (F2 L2 U' L2 D)
        - After (F2 U2 L2 F2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (F2 U2 L2 F2 U R2 U) // no good
    - (L2 U L2 B2 D')
        - After (L2), 1qt edges will be RH (good) and FD (bad): +1+0+2(+3)
            - (L2 U' L2 U2 R2 U) // no good
    - (L2 U L2 B2 D)
        - After (L2 U2 R2), 1qt edges will be RH (good) and FD (bad): +1+2+0(+3)
            - (L2 U2 R2 U' R2 U') // no good
    - (L2 U L2 F2 D)
        - After (L2 F2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (L2 F2 U2 R2 U F2 U) // no good
    - (R2 D B2 U')
        - After (F2 R2 U2 F2), 1qt edges will be RH (good) and FH (good): +0+3+1(+0)
            - (F2 R2 U2 F2 U' B2 R2 U') // no good
    - (R2 D B2 U)
        - After (L2 F2 B2), 1qt edges will be RH (good) and FH (good): +0+2+3(+0)
            - (L2 F2 B2 U B2 U2 R2 F2 D') // no good
    - (R2 D F2 U')
        - After (B2 U2 B2), 1qt edges will be RD (bad) and FH (good): +0+2+0(+3)
            - (B2 U2 B2 U B2 U') // no good
    - (R2 D L2 B2 U)
        - After (L2 B2 U2 L2), 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - (L2 B2 U2 L2 U B2 L2 U) // no good
    - (R2 D L2 F2 U)
        - After (R2 U2 R2), 1qt edges will be RH (good) and FV (bad): +1+2+0(+3)
            - (R2 U2 R2 U' R2 U') // no good
    - (R2 D R2 B2 D)
        - After (F2 L2 U2 F2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (F2 L2 U2 F2 U R2 U') // no good
    - D (B2 L2 U')
        - After (F2 R2), 1qt edges will be FV (bad) and RD (good), fr=1: +1+1+0(+3)
            - (F2 R2 U F2 U) // no good
    - D (B2 R2 U')
        - After (B2), 1qt edges will be FD (good) and RV (bad): +1+0+2(+3)
            - (B2 U L2 U2 R2 U') // no good
    - D (B2 R2 U)
        - After (B2 U2 B2), 1qt edges will be FD (good) and RV (bad): +1+2+0(+3)
            - (B2 U2 B2 U R2 U') // no good
    - D (F2 R2 D')
        - After (F2 R2 F2 B2), 1qt edges will be FD (good) and RH (good): +1+3+2(+0)
            - (F2 R2 F2 B2 U' L2 U2 R2 U') // no good
    - D (F2 R2 D)
        - After (F2 B2 R2 U2 B2 R2), 1qt edges will be FD (good) and RH (good): +1+5+0(+0)
            - (F2 B2 R2 U2 B2 R2 U' B2 U) // no good
    - D (L2 U')
        - After (R2 L2 B2 U2 R2 B2), 1qt edges will be FD (good) and RH (good): +0+5+1(+0)
            - (R2 L2 B2 U2 R2 B2 U B2 L2 U) // no good
    - D (L2 U)
        - After (L2 B2 R2 L2), 1qt edges will be FD (good) and RH (good): +0+3+3(+0)
            - (L2 B2 R2 L2 U F2 L2 U2 F2 D') // no good
    - D B2 U
        - After R2 B2 L2 B2, 1qt edges will be RD (good) and FH (good): +0+3+3(+0)
            - R2 B2 L2 B2 U' F2 L2 U2 F2 D' // no good
    - D L2 B2 U
        - After F2 U2 B2, 1qt edges will be RD (good) and FD (good): +1+2+1(+1)
            - F2 U2 B2 U' R2 B2 D' // no good

Skeleton #3 based on corner solution B2 D F2 U F2 U' R2 D' F2 R2. L=9, 5 spare moves. FD corners on normal, FD corners on inverse.

- F2 U B2 D
    - After L2 F2 B2, 1qt edges will be FD (good) and RH (good): +0+2+2(+0)
        - L2 F2 B2 U B2 U2 F2 U // no good
- **(F2 U' F2 R2 D)**
    - After (F2), 1qt edges will be FD (good) and RH (good): +1+0+2(+0)
        - **(F2 U F2 U2 B2 U F2 R2 L2) // 14**
- **(F2 U' F2 R2 D')**
    - After (F2 U2 B2), 1qt edges will be FD (good) and RH (good): +1+2+0(+0)
        - **(F2 U2 B2 U B2 U' B2 L2 R2) // 14**
- 14 more near-miss HTRs
    - (B2 D' B2 L2 U)
        - After (R2 B2), 1qt edges will be FD (good) and RH (good): +1+1+3(+0)
            - (R2 B2 U' B2 U2 R2 B2 U') // no good
    - (B2 D' F2 L2 U')
        - After (B2 U2 B2), 1qt edges will be FD (good) and RD (good): +1+2+0(+1)
            - (B2 U2 B2 U B2 U') // no good
    - (B2 D' R2 U')
        - After (L2 B2), 1qt edges will be FD (good) and RH (good), fr=1: +0+1+1(+3)
            - (L2 B2 U' L2 F2 D') // no good
    - (B2 D' R2 U)
        - After (L2 B2 U2 F2 R2), 1qt edges will be FD (good) and RH (good): +0+4+1(+0)
            - (L2 B2 U2 F2 R2 U' L2 B2 U) // no good
    - (F2 U' F2 L2 D')
        - After (L2 U2 B2 R2), 1qt edges will be FD (good) and RD (good): +1+3+0(+1)
            - (L2 U2 B2 R2 U' L2 U') // no good
    - (F2 U' F2 L2 D)
        - After (F2 L2), 1qt edges will be FD (good) and RD (good): +1+1+2(+1)
            - (F2 L2 U' R2 U2 L2 U) // no good
    - (F2 U' F2 R2 D')
        - After (F2 U2 B2), 1qt edges will be FD (good) and RH (good): +1+2+2(+0)
            - (F2 U2 B2 U R2 L2 F2 D) // no good
    - (F2 U' F2 R2 D)
        - After (F2), 1qt edges will be FD (good) and RH (good): +1+0+4(+0)
            - (F2 U B2 U2 R2 L2 F2 D') // no good
    - (L2 F2 U F2 D')
        - After (F2 L2 U2 F2), 1qt edges will be FD (good) and RD (good): +1+3+0(+1)
            - (F2 L2 U2 F2 U' B2 U') // no good
    - (R2 F2 U B2 D')
        - After (R2 U2 R2), 1qt edges will be FD (good) and RD (good): +1+2+0(+1)
            - (R2 U2 R2 U L2 U') // no good
    - B2 D L2 B2 U'
        - After B2, 1qt edges will be FD (good) and RD (good): +1+0+3(+1)
            - B2 U' F2 U2 L2 B2 U' // no good
    - B2 D L2 F2 D
        - After R2 B2 U2 R2, 1qt edges will be FD (good) and RD (good): +1+3+0(+1)
            - R2 B2 U2 R2 U L2 U // no good
    - F2 U B2 D'
        - After L2 F2 B2 U2 R2, 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - L2 F2 B2 U2 R2 U F2 U' // no good
    - L2 B2 D' L2 U
        - After R2 F2 U2 R2, 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - R2 F2 U2 R2 U R2 B2 D' // no good

Skeleton #4 based on corner solution B2 D' B2 U' L2 U B2 D R2. L=9, 5 spare moves. RD corners on normal, FD corners on inverse.

- B2 D' B2 U'
    - After F2 L2, 1qt edges will be RH (bad) and FD (good): +0+1+0(+3)
        - F2 L2 U' L2 U' // no good
- **R2 F2 U L2 U**
    - After F2 L2, 1qt edges will be RD (good) and FD (good): +1+1+1(+1)
        - **F2 L2 U R2 B2 D' L2 F2 // 13**
- **L2 B2 D R2 U**
    - After R2, 1qt edges will be RD (good) and FH (good): +1+0+4(+0)
        - **R2 U F2 R2 F2 U2 R2 U L2 // 14**
- **F2 U' L2 B2 D**
    - After B2, 1qt edges will be RD (good) and FH (good): +1+0+4(+0)
        - **B2 U R2 F2 L2 U2 B2 D L2 // 14**
- **(R2 D' F2 U')**
    - After (F2), 1qt edges will be FD (good) and RD (good): +0+0+4(+1)
        - **(F2 U' R2 F2 R2 U2 F2 U' F2 R2) // 14**
- 21 more near-miss HTRs
    - (B2 R2 D L2 U)
        - After (L2), 1qt edges will be FD (good) and RH (good): +1+0+4(+0)
            - (L2 U F2 R2 F2 U2 L2 U') // no good
    - (F2 L2 U L2 D)
        - After (F2 L2 F2 R2), 1qt edges will be FD (good) and RD (good): +1+3+0(+1)
            - (F2 L2 F2 R2 U F2 U) // no good
    - (F2 R2 D L2 U)
        - After (F2 R2 F2 R2), 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - (F2 R2 F2 R2 U R2 U') // no good
    - (F2 R2 D R2 U)
        - After (R2 F2 R2 F2), 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - (R2 F2 R2 F2 U R2 U) // no good
    - (L2 U' F2 U')
        - After (B2 U2 L2 F2 R2), 1qt edges will be FD (good) and RH (good): +0+4+1(+0)
            - (B2 U2 L2 F2 R2 U F2 R2 U') // no good
    - (L2 U' R2 F2 U)
        - After (L2), 1qt edges will be FD (good) and RH (good): +1+0+4(+0)
            - (L2 U' F2 U2 F2 L2 F2 D') // no good
    - (R2 D' F2 U')
        - After (F2), 1qt edges will be FD (good) and RD (good): +0+0+4(+1)
            - (F2 U F2 R2 B2 L2 F2 D) // no good
    - (R2 D' L2 F2 U)
        - After (B2 R2), 1qt edges will be FV (bad) and RD (good): +1+1+0(+3)
            - (B2 R2 U B2 U') // no good
    - B2 D' B2 U
        - After R2 F2 L2 U2 F2, 1qt edges will be RD (good) and FD (good): +0+4+0(+1)
            - R2 F2 L2 U2 F2 U' R2 U // no good
    - B2 D' L2 B2 U
        - After F2, 1qt edges will be RD (good) and FH (good): +1+0+4(+0)
            - F2 U L2 F2 L2 U2 L2 U' // no good
    - B2 D' L2 F2 D
        - After L2 F2, 1qt edges will be RH (bad) and FD (good): +1+1+0(+3)
            - L2 F2 U B2 U // no good
    - B2 D' R2 B2 U
        - After L2 F2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - L2 F2 U F2 U // no good
    - B2 D' R2 F2 U
        - After R2, 1qt edges will be RD (good) and FD (good): +1+0+3(+1)
            - R2 U' F2 B2 L2 F2 D // no good
    - F2 U' L2 B2 D
        - After B2 R2 F2 L2, 1qt edges will be RD (good) and FD (good): +1+3+0(+1)
            - B2 R2 F2 L2 U L2 U // no good
    - F2 U' L2 F2 U
        - After B2 L2 F2 R2, 1qt edges will be RD (good) and FD (good): +1+3+0(+1)
            - B2 L2 F2 R2 U F2 U // no good
    - F2 U' R2 B2 D
        - After F2, 1qt edges will be RD (good) and FH (good): +1+0+4(+0)
            - F2 U R2 B2 R2 U2 B2 U' // no good
    - F2 U' R2 F2 U
        - After F2 R2 B2 L2, 1qt edges will be RD (good) and FD (good): +1+3+0(+1)
            - F2 R2 B2 L2 U B2 U // no good
    - L2 B2 D R2 U
        - After R2, 1qt edges will be RD (good) and FH (good): +1+0+4(+0)
            - R2 U B2 L2 B2 U2 R2 U' // no good
    - R2 B2 D L2 U
        - After L2 B2 R2 F2, 1qt edges will be RD (good) and FH (good): +1+3+1(+0)
            - L2 B2 R2 F2 U R2 B2 U' // no good
    - R2 B2 D R2 U
        - After B2 L2 F2 R2, 1qt edges will be RD (good) and FH (good): +1+3+1(+0)
            - B2 L2 F2 R2 U R2 F2 U' // no good
    - R2 F2 U L2 U
        - After F2 L2, 1qt edges will be RD (good) and FD (good): +1+1+1(+1)
            - F2 L2 U L2 F2 U // no good

Skeleton #5 based on corner solution D L2 U2 F2 U L2 U' F2 R2 D. L=9, 5 spare moves. HH corners on normal, HH corners on inverse.

- (D') U
    - After L2 B2 U2 F2, 1qt edges will be RV (bad) and FH (good): +0+1+1(+3)
        - L2 B2 U2 F2 U' R2 F2 D' // no good
- **D' B2 U2 B2 R2 U**
    - After B2, 1qt edges will be RH (good) and FD (bad): +1+0+1(+3)
        - **B2 U R2 B2 U' R2 B2 R2 // 14**
- **(D' L2 U')**
    - After (F2), 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
        - **(F2 U' B2 R2 B2 R2 U2 F2 U L2 R2) // 14**
- 23 more near-miss HTRs
    - (D' L2 U')
        - After (F2), 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - (F2 U' F2 L2 F2 R2 U2 B2 D') // no good
    - (D' R2 U')
        - After (F2 L2), 1qt edges will be RV (bad) and FH (good): +0+1+1(+3)
            - (F2 L2 U' B2 U2 F2 R2 U) // no good
    - (D') U'
        - After F2 L2 U2 L2, 1qt edges will be RV (bad) and FH (good): +0+1+1(+3)
            - F2 L2 U2 L2 U R2 B2 D // no good
    - D B2 L2 U2 L2 U'
        - After F2 L2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - F2 L2 U' F2 R2 L2 D' // no good
    - D B2 U2 F2 R2 D
        - After B2 U2 R2 F2, 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - B2 U2 R2 F2 U' B2 U' // no good
    - D B2 U2 F2 R2 D'
        - After L2 B2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - L2 B2 U' B2 U2 B2 U // no good
    - D F2 L2 U2 L2 U'
        - After R2 B2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - R2 B2 U' R2 L2 B2 D' // no good
    - D F2 L2 U2 R2 D'
        - After R2 B2 R2 L2, 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - R2 B2 R2 L2 U' R2 U' // no good
    - D F2 U2 B2 L2 U
        - After L2 U2 B2 R2, 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - L2 U2 B2 R2 U' F2 U' // no good
    - D L2 U2 B2 U
        - After B2, 1qt edges will be RH (good) and FD (bad): +0+0+1(+3)
            - B2 U' L2 B2 U // no good
    - D L2 U2 F2 U
        - After L2, 1qt edges will be RV (bad) and FH (good): +0+0+1(+3)
            - L2 U' B2 R2 D' // no good
    - D L2 U2 L2 B2 U'
        - After R2, 1qt edges will be RH (good) and FD (bad): +1+0+0(+3)
            - R2 U B2 U // no good
    - D L2 U2 L2 F2 U'
        - After R2 F2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - R2 F2 U' F2 B2 L2 D' // no good
    - D R2 U2 R2 B2 D'
        - After F2 L2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - F2 L2 U' B2 R2 L2 D' // no good
    - D R2 U2 R2 F2 D'
        - After L2 B2 R2 L2, 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - L2 B2 R2 L2 U' B2 U' // no good
    - D' (U')
        - After (F2 U2 R2 F2 R2), 1qt edges will be FV (good) and RD (good): +0+4+1(+0)
            - (F2 U2 R2 F2 R2 U' L2 F2 D') // no good
    - D' B2 U2 B2 R2 U
        - After F2, 1qt edges will be RV (bad) and FH (good): +1+0+1(+3)
            - F2 U F2 L2 D' // no good
    - D' B2 U2 R2 U'
        - After R2, 1qt edges will be RV (bad) and FH (good): +0+0+1(+3)
            - R2 U' F2 L2 D' // no good
    - D' F2 U2 R2 U'
        - After F2, 1qt edges will be RH (good) and FD (bad): +0+0+1(+3)
            - F2 U' R2 F2 U // no good
    - D' L2 B2 U2 B2 D
        - After L2 B2 R2 L2, 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - L2 B2 R2 L2 U' B2 U' // no good
    - D' L2 F2 U2 F2 D
        - After F2 L2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - F2 L2 U' B2 R2 L2 D' // no good
    - D' R2 B2 U2 F2 U
        - After R2, 1qt edges will be RH (good) and FD (bad): +1+0+0(+3)
            - R2 U B2 U // no good
    - D' R2 F2 U2 B2 U
        - After R2 F2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - R2 F2 U' F2 B2 L2 D' // no good

Skeleton #6 based on corner solution B2 D L2 U2 F2 U L2 U' R2 D'. L=10, 4 spare moves. HH corners on normal, FD corners on inverse.

- (D) B2 D
    - After R2 B2 U2 F2, 1qt edges will be FV (bad) and RH (good), fr=1: +0+1+0(+3)
        - R2 B2 U2 F2 U' F2 U // no good
- **B2 D' R2 F2 U2 F2 U**
    - After R2, 1qt edges will be RD (bad) and FH (good): +1+0+0(+3)
        - **R2 U R2 U F2 R2 B2 // 14**
- On inverse: no variants with lower bound small enough.
- 18 more near-miss HTRs
    - (D) B2 D'
        - After L2 F2 L2 B2 R2 U2 R2, 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - L2 F2 L2 B2 R2 U2 R2 U' L2 U // no good
    - B2 D L2 U2 L2 B2 U'
        - After B2 L2, 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - B2 L2 U' R2 F2 D // no good
    - B2 D L2 U2 L2 F2 U'
        - After L2 B2, 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - L2 B2 U' B2 U // no good
    - B2 D R2 B2 U2 F2 U
        - After F2 U2 F2, 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - F2 U2 F2 U F2 U' // no good
    - B2 D R2 U2 F2 U
        - After F2 U2 F2 B2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - F2 U2 F2 B2 U F2 U' // no good
    - B2 D R2 U2 F2 U'
        - After F2 B2 U2 B2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - F2 B2 U2 B2 U' F2 U' // no good
    - B2 D R2 U2 R2 B2 D'
        - After B2 R2, 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - B2 R2 U' L2 U' // no good
    - B2 D R2 U2 R2 F2 U'
        - After B2 L2, 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - B2 L2 U' R2 B2 U // no good
    - B2 D' B2 L2 U2 L2 U
        - After F2, 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - F2 U F2 U2 F2 U' // no good
    - B2 D' B2 L2 U2 L2 U'
        - After B2 U2 F2, 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - B2 U2 F2 U B2 U' // no good
    - B2 D' B2 U2 B2 R2 D
        - After R2, 1qt edges will be RV (bad) and FH (good): +1+0+0(+3)
            - R2 U F2 U' // no good
    - B2 D' B2 U2 L2 U
        - After F2 B2 U2 F2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - F2 B2 U2 F2 U' B2 U' // no good
    - B2 D' B2 U2 L2 U'
        - After B2 U2 F2 B2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - B2 U2 F2 B2 U B2 U' // no good
    - F2 U L2 U2 R2 F2 U'
        - After B2 L2, 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - B2 L2 U' R2 U // no good
    - F2 U R2 U2 B2 D
        - After F2 R2, 1qt edges will be RV (bad) and FH (good): +0+1+0(+3)
            - F2 R2 U B2 U // no good
    - F2 U' B2 U2 R2 D'
        - After B2 L2, 1qt edges will be RV (bad) and FH (good): +0+1+0(+3)
            - B2 L2 U F2 U // no good
    - R2 B2 D L2 U2 B2 U
        - After R2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - R2 U R2 F2 D // no good
    - R2 B2 D' F2 U2 R2 U'
        - After L2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - L2 U L2 B2 D // no good

Skeleton #7 based on corner solution L2 U F2 D B2 U R2 U2 B2 D B2. L=11, 3 spare moves. FD corners on normal, RD corners on inverse.

- **L2 U R2 F2 U'**
    - After R2 B2, 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
        - **R2 B2 U' F2 L2 U2 L2 U F2 // 14**
        - R2 B2 U L2 B2 U2 F2 U // no good
- **(B2 D R2 U2 B2 U)**
    - After (R2 B2), 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
        - **(R2 B2 U' B2 R2 U R2 B2) // 14**
- **(B2 D' F2 U2 L2 U')**
    - After (L2 F2), 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
        - **(L2 F2 U' F2 L2 U L2 F2) // 14**
- **(B2 D' F2 U2 F2 R2 U)**
    - After (L2 B2), 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
        - **(L2 B2 U R2 B2 D' L2) // 14**
- 20 more near-miss HTRs
    - (B2 D L2 U2 B2 U)
        - After (B2 R2), 1qt edges will be RD (good) and FD (good): +0+1+0(+1)
            - (B2 R2 U' R2 U') // no good
    - (B2 D L2 U2 F2 U)
        - After (R2 B2), 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
            - (R2 B2 U' F2 R2 U') // no good
    - (B2 D R2 U2 B2 U)
        - After (R2 B2), 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
            - (R2 B2 U' F2 L2 D') // no good
    - (B2 D R2 U2 F2 D)
        - After (L2 B2), 1qt edges will be RD (good) and FD (good): +0+1+0(+1)
            - (L2 B2 U' F2 U') // no good
    - (B2 D' B2 U2 L2 D')
        - After (L2 B2), 1qt edges will be RD (good) and FD (good): +0+1+0(+1)
            - (L2 B2 U' F2 U') // no good
    - (B2 D' B2 U2 R2 U')
        - After (L2 F2), 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
            - (L2 F2 U' B2 L2 U') // no good
    - (B2 D' F2 U2 F2 R2 U)
        - After (L2 B2), 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - (L2 B2 U L2 F2 U) // no good
    - (B2 D' F2 U2 L2 U')
        - After (L2 F2), 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
            - (L2 F2 U' B2 R2 D') // no good
    - (B2 D' F2 U2 R2 U')
        - After (F2 L2), 1qt edges will be RD (good) and FD (good): +0+1+0(+1)
            - (F2 L2 U' L2 U') // no good
    - (B2 D' L2 B2 U2 B2 U)
        - After (F2), 1qt edges will be RD (good) and FH (good): +1+0+0(+0)
            - (F2 U' F2 U) // no good
    - (F2 U L2 U2 F2 D)
        - After (B2), 1qt edges will be RH (bad) and FD (good): +0+0+0(+3)
            - (B2 U F2 U) // no good
    - (F2 U L2 U2 L2 B2 U')
        - After (F2 R2), 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - (F2 R2 U F2 U) // no good
    - (F2 U R2 U2 F2 D)
        - After (B2 L2), 1qt edges will be RD (good) and FD (good): +0+1+0(+1)
            - (B2 L2 U' L2 U') // no good
    - (F2 U' F2 U2 L2 D')
        - After (F2), 1qt edges will be RH (bad) and FD (good): +0+0+0(+3)
            - (F2 U B2 U) // no good
    - (F2 U' F2 U2 R2 D')
        - After (F2 R2), 1qt edges will be RD (good) and FD (good): +0+1+0(+1)
            - (F2 R2 U' R2 U') // no good
    - (L2 F2 U B2 U2 R2 U)
        - After (R2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (R2 U' R2 U2 R2 U') // no good
    - (L2 F2 U' R2 U2 B2 U')
        - After (R2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (R2 U' R2 U2 R2 U') // no good
    - (R2 B2 D L2 U2 F2 U)
        - After (R2), 1qt edges will be RD (good) and FD (good): +1+0+1(+1)
            - (R2 U' R2 F2 U') // no good
    - (R2 B2 D' B2 U2 R2 U')
        - After (L2), 1qt edges will be RD (good) and FD (good): +1+0+1(+1)
            - (L2 U' L2 B2 U') // no good
    - R2 U F2 R2 U'
        - After F2, 1qt edges will be FD (good) and RH (good): +1+0+2(+0)
            - F2 U B2 R2 U2 F2 L2 U' // no good

Skeleton #8 based on corner solution L2 U' R2 U' F2 U F2 U2 R2 U R2. L=11, 3 spare moves. RD corners on normal, RD corners on inverse.

- L2 U' L2 U'
    - After L2, 1qt edges will be RD (good) and FH (good): +0+0+1(+0)
        - L2 U' B2 U2 F2 R2 U // no good
- **R2 U' F2 U'**
    - After F2 L2, 1qt edges will be RD (good) and FH (good): +0+1+2(+0)
        - **F2 L2 U F2 L2 U2 B2 R2 D L2 // 14**
- **R2 U' R2 F2 U**
    - After B2, 1qt edges will be RD (good) and FH (good): +1+0+0(+0)
        - **B2 U R2 U2 F2 D L2 B2 F2 // 14**
        - **B2 U' F2 U2 R2 D' R2 F2 B2 // 14**
- 25 more near-miss HTRs
    - (L2 U B2 U2 R2 U)
        - After (R2), 1qt edges will be RD (good) and FH (good): +0+0+3(+0)
            - (R2 U' R2 U2 F2 R2 U) // no good
    - (L2 U L2 U2 F2 D)
        - After (L2), 1qt edges will be RH (bad) and FD (good): +0+0+0(+3)
            - (L2 U' R2 U') // no good
    - (L2 U L2 U2 R2 F2 U')
        - After (L2), 1qt edges will be RD (good) and FH (good): +1+0+1(+0)
            - (L2 U F2 R2 D') // no good
    - (L2 U R2 U2 R2 F2 U')
        - After (F2), 1qt edges will be RD (good) and FH (good): +1+0+1(+0)
            - (F2 U F2 L2 D') // no good
    - (L2 U' F2 U2 B2 R2 U)
        - After (F2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (F2 U F2 R2 L2 D') // no good
    - (L2 U' F2 U2 L2 D')
        - After (R2), 1qt edges will be RH (bad) and FD (good): +0+0+0(+3)
            - (R2 U' L2 U') // no good
    - (L2 U' R2 U2 B2 U')
        - After (R2), 1qt edges will be RD (good) and FH (good): +0+0+3(+0)
            - (R2 U' R2 U2 F2 R2 U) // no good
    - (R2 D B2 L2 U2 R2 U')
        - After (L2 F2), 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - (L2 F2 U' L2 B2 U') // no good
    - (R2 D B2 U2 L2 D')
        - After (L2 F2 U2 R2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (L2 F2 U2 R2 U R2 U') // no good
    - (R2 D F2 L2 U2 L2 U')
        - After (L2 F2), 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - (L2 F2 U' B2 R2 D) // no good
    - (R2 D F2 L2 U2 R2 U')
        - After (F2 L2), 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - (F2 L2 U' L2 U') // no good
    - (R2 D L2 U2 R2 B2 U')
        - After (F2 L2), 1qt edges will be RD (good) and FD (good): +1+1+0(+1)
            - (F2 L2 U' L2 U) // no good
    - (R2 D R2 U2 B2 U)
        - After (F2 R2), 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
            - (F2 R2 U B2 L2 D) // no good
    - (R2 D' F2 U2 B2 R2 U)
        - After (B2 R2), 1qt edges will be RD (good) and FD (good): +1+1+0(+1)
            - (B2 R2 U' R2 U') // no good
    - (R2 D' F2 U2 L2 U')
        - After (B2 L2), 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
            - (B2 L2 U F2 R2 D) // no good
    - (R2 D' L2 B2 U2 B2 U)
        - After (F2 R2), 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - (F2 R2 U' F2 U') // no good
    - (R2 D' L2 F2 U2 F2 U)
        - After (R2 F2), 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - (R2 F2 U' L2 B2 D') // no good
    - (R2 D' R2 B2 U2 F2 D)
        - After (L2 F2), 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - (L2 F2 U' R2 U') // no good
    - (R2 D' R2 F2 U2 B2 U)
        - After (L2 B2), 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - (L2 B2 U' L2 F2 D') // no good
    - (R2 D' R2 U2 F2 D)
        - After (L2 F2 U2 R2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (L2 F2 U2 R2 U R2 U') // no good
    - L2 U' L2 U
        - After R2 U2 L2, 1qt edges will be RD (good) and FH (good): +0+2+1(+0)
            - R2 U2 L2 U F2 R2 U2 L2 U // no good
    - R2 U' F2 U
        - After R2 U2 F2 L2, 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - R2 U2 F2 L2 U L2 U2 B2 D' // no good
    - R2 U' F2 U'
        - After B2 R2, 1qt edges will be RD (good) and FH (good): +0+1+2(+0)
            - B2 R2 U' B2 R2 U2 B2 L2 U // no good
    - R2 U' L2 B2 U
        - After F2 R2, 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - F2 R2 U B2 U2 B2 L2 D // no good
    - R2 U' R2 F2 U
        - After B2, 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - B2 U R2 U2 R2 L2 B2 U' // no good

Hard to find solutions:

Skeleton #57 based on corner solution D L2 U F2 D B2 U L2 U' L2 U' R2 B2. L=12, 2 spare moves. RD corners on normal, HH corners on inverse.

- **D L2 U F2 D F2 D**
    - After R2, 1qt edges will be RD (good) and FD (good): +0+0+0(+1)
        - **R2 U' B2 U' R2 B2 // 13**
- **D (B2 R2 U B2 D B2 D')**
    - After (R2), 1qt edges will be RD (good) and FH (good): +1+0+0(+0)
        - **(R2 U' B2 U' R2) // 13**

Optimal is 12. Found 12 on skeleton #1.

### 2c4, scramble 3

`R' U' F R2 U2 R' F' B R L B' R F' R2 U R2 D R2 U2 D' R2 F2 D R' U' F`

2c4 4e, goal 14.

Skeleton #1 based on corner solution U R2 U' R2 U R2 U' R2 U2 F2. L=10, 4 spare moves. DD corners on normal, HH corners on inverse.

- U L2 D'
    - After R2 U2 F2 R2 B2, 1qt edges will be FD (good) and RV (good): +0+4+0(+0)
        - R2 U2 F2 R2 B2 U B2 U' // no good
- **U (B2 U2 F2 R2 U')**
    - After (L2), 1qt edges will be RD (good) and FH (good): +1+0+1(+0)
        - **(L2 U F2 R2 D B2 F2 R2) // 14**
- 26 more near-miss HTRs
    - (B2 U2 F2 R2 D' B2 D)
        - After (F2 R2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (F2 R2 U B2 U) // no good
    - (B2 U2 R2 D B2 L2 D)
        - After (R2 F2 B2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (R2 F2 B2 U' B2 U) // no good
    - (B2 U2 R2 D L2 D')
        - After (R2 F2), 1qt edges will be RH (good) and FV (bad): +0+1+0(+3)
            - (R2 F2 U' L2 U) // no good
    - (F2 U2 R2 U L2 U')
        - After (R2 B2), 1qt edges will be RV (bad) and FH (good): +0+1+0(+3)
            - (R2 B2 U' F2 U) // no good
    - (F2 U2 R2 U R2 D')
        - After (R2 L2 F2), 1qt edges will be RH (good) and FH (good): +0+2+0(+0)
            - (R2 L2 F2 U F2 U) // no good
    - (R2 U2 F2 U B2 D')
        - After (B2 U2 L2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (B2 U2 L2 B2 U' B2 U) // no good
    - (U2 R2 U2 F2 U' R2 D')
        - After (R2 L2 F2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (R2 L2 F2 U F2 U) // no good
    - U (B2 L2 U2 L2 D')
        - After (F2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (F2 U F2 U2 B2 U) // no good
    - U (B2 L2 U2 L2 D)
        - After (F2 U2 B2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (F2 U2 B2 U B2 U') // no good
    - U (B2 R2 U2 L2 D')
        - After (B2), 1qt edges will be RD (good) and FD (good): +1+0+2(+1)
            - (B2 U F2 U2 F2 U') // no good
    - U (B2 R2 U2 L2 D)
        - After (B2 U2 F2), 1qt edges will be RD (good) and FD (good): +1+2+0(+1)
            - (B2 U2 F2 U F2 U) // no good
    - U (B2 U2 F2 L2 U')
        - After (F2), 1qt edges will be RD (good) and FD (good): +1+0+1(+1)
            - (F2 U F2 L2 D) // no good
    - U (B2 U2 F2 R2 U')
        - After (L2), 1qt edges will be RD (good) and FH (good): +1+0+1(+0)
            - (L2 U B2 L2 U') // no good
    - U (B2 U2 L2 D)
        - After (B2), 1qt edges will be RD (good) and FD (good): +0+0+2(+1)
            - (B2 U' R2 L2 B2 D) // no good
    - U (B2 U2 R2 D)
        - After (B2 R2), 1qt edges will be RH (bad) and FD (good): +0+1+0(+3)
            - (B2 R2 U R2 U') // no good
    - U (F2 U2 F2 L2 U')
        - After (R2), 1qt edges will be RD (good) and FD (good): +1+0+1(+1)
            - (R2 U F2 R2 U) // no good
    - U (F2 U2 F2 R2 U')
        - After (B2), 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
            - (B2 U R2 L2 F2 R2 U) // no good
    - U (F2 U2 L2 U)
        - After (B2 U2 R2 B2 L2), 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - (B2 U2 R2 B2 L2 U' B2 U') // no good
    - U (L2 U2 F2 U)
        - After (R2), 1qt edges will be RD (good) and FD (good), fr=1: +0+0+1(+3)
            - (R2 U F2 R2 U') // no good
    - U (L2 U2 R2 F2 U')
        - After (B2), 1qt edges will be RD (good) and FH (good), fr=1: +1+0+1(+2)
            - (B2 U' F2 R2 U) // no good
    - U (R2 U2 F2 U)
        - After (B2), 1qt edges will be RD (good) and FH (good): +0+0+3(+0)
            - (B2 U' R2 U2 B2 R2 D') // no good
    - U (U2 F2 U2 R2 U')
        - After (B2), 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
            - (B2 U' R2 U2 B2 R2 D') // no good
    - U (U2 L2 U2 B2 D')
        - After (F2), 1qt edges will be RD (good) and FD (good): +1+0+2(+1)
            - (F2 U' R2 L2 F2 D) // no good
    - U F2 R2 U
        - After L2 B2, 1qt edges will be FV (good) and RD (good): +1+1+2(+0)
            - L2 B2 U R2 L2 B2 D // no good
    - U L2 D
        - After R2 U2 R2, 1qt edges will be FD (good) and RD (good): +0+2+0(+2)
            - R2 U2 R2 U' L2 U' // no good
    - U R2 U'
        - After R2 U2 L2 B2 L2, 1qt edges will be FV (good) and RD (good): +0+4+0(+0)
            - R2 U2 L2 B2 L2 U F2 U' // no good

Skeleton #2 based on corner solution U' R2 U R2 U' R2 U R2 F2. L=8, 6 spare moves. RD corners on normal, HH corners on inverse.

- U' L2 U
    - After F2 U2 L2 B2 R2, 1qt edges will be RD (good) and FD (good): +0+4+1(+1)
        - F2 U2 L2 B2 R2 U' B2 R2 U' // no good
- 17 more near-miss HTRs
    - (B2 L2 D' R2 D')
        - After (F2 R2 B2 U2 L2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (F2 R2 B2 U2 L2 U F2 U') // no good
    - (B2 L2 D' R2 D)
        - After (R2 F2 R2 B2 R2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (R2 F2 R2 B2 R2 U' F2 U) // no good
    - (F2 L2 D' L2 D')
        - After (B2 L2 F2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (B2 L2 F2 U2 R2 U B2 U') // no good
    - (F2 L2 D' L2 D)
        - After (R2 F2 L2 B2 R2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (R2 F2 L2 B2 R2 U' B2 U) // no good
    - (R2 U F2 D')
        - After (L2), 1qt edges will be RV (bad) and FD (bad): +0+0+0(+6)
            - (L2 U R2 U) // no good
    - U' (B2 L2 D')
        - After (R2 U2 F2 R2 B2), 1qt edges will be RD (good) and FD (good): +1+4+0(+1)
            - (R2 U2 F2 R2 B2 U R2 U') // no good
    - U' (B2 R2 D')
        - After (B2), 1qt edges will be RV (bad) and FV (bad): +1+0+0(+5)
            - (B2 U F2 U) // no good
    - U' (F2 L2 U')
        - After (L2 F2), 1qt edges will be RD (good) and FH (good): +1+1+4(+0)
            - (L2 F2 U' L2 U2 F2 L2 B2 D) // no good
    - U' (F2 L2 U)
        - After (B2 U2 L2 F2), 1qt edges will be RD (good) and FH (good): +1+3+2(+0)
            - (B2 U2 L2 F2 U' R2 U2 R2 U') // no good
    - U' (F2 R2 U')
        - After (F2 L2), 1qt edges will be RD (good) and FH (good): +1+1+4(+0)
            - (F2 L2 U L2 B2 R2 U2 B2 D) // no good
    - U' (F2 R2 U)
        - After (F2 L2 F2 U2 L2 F2), 1qt edges will be RD (good) and FH (good): +1+5+0(+0)
            - (F2 L2 F2 U2 L2 F2 U F2 U) // no good
    - U' (L2 U)
        - After (F2 R2 F2 R2 F2), 1qt edges will be RD (good) and FD (good): +0+4+1(+1)
            - (F2 R2 F2 R2 F2 U' R2 F2 U') // no good
    - U' B2 L2 D
        - After B2 L2 F2 U2 L2, 1qt edges will be RD (good) and FD (good): +1+4+0(+1)
            - B2 L2 F2 U2 L2 U' L2 U' // no good
    - U' B2 L2 D'
        - After L2 B2 R2 F2 L2, 1qt edges will be RD (good) and FD (good): +1+4+0(+1)
            - L2 B2 R2 F2 L2 U R2 U' // no good
    - U' B2 R2 D
        - After F2 R2 U2 F2, 1qt edges will be RD (good) and FH (good): +1+3+2(+0)
            - F2 R2 U2 F2 U' R2 U2 R2 U' // no good
    - U' B2 R2 D'
        - After F2 B2 R2, 1qt edges will be RV (bad) and FD (good): +1+2+0(+3)
            - F2 B2 R2 U R2 U // no good
    - U' F2 L2 U'
        - After R2 F2 B2, 1qt edges will be RD (good) and FD (good): +1+2+2(+1)
            - R2 F2 B2 U B2 R2 L2 D' // no good

Skeleton #3 based on corner solution U2 R2 U' R2 U' L2 D R2 D' R2 F2. L=10, 4 spare moves. RD corners on normal, RV corners on inverse.

- U2 R2 U' R2 U'
    - After F2 U2 L2 U2 L2, 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
        - F2 U2 L2 U2 L2 U L2 U // no good
- 4 more near-miss HTRs
    - (R2 U' B2 D)
        - After (R2 F2), 1qt edges will be RH (bad) and FH (good), fr=1: +0+1+0(+2)
            - (R2 F2 U F2 U) // no good
    - U2 B2 R2 U B2 D
        - After B2 L2, 1qt edges will be RD (good) and FH (good): +1+1+2(+0)
            - B2 L2 U' B2 U2 F2 U // no good
    - U2 R2 U' L2 D
        - After B2 L2 U2 L2 B2, 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - B2 L2 U2 L2 B2 U' B2 U' // no good
    - U2 R2 U' R2 U
        - After L2 U2 F2 L2, 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - L2 U2 F2 L2 U L2 U // no good

Skeleton #4 based on corner solution U2 R2 U R2 U R2 U' R2 U R2 U2 F2. L=12, 2 spare moves. DD corners on normal, RV corners on inverse.

- On normal: no variants with lower bound small enough.
- (B2 U2 L2 U' L2 U)
    - After (R2 F2), 1qt edges will be RV (good) and FH (good), fr=1: +0+1+0(+1)
        - (R2 F2 U B2 U') // no good

Skeleton #5 based on corner solution U R2 U2 F2 U' R2 U' F2 U R2 U2. L=11, 3 spare moves. RV corners on normal, HH corners on inverse.

- U' R2 U2 R2 F2 U'
    - After R2, 1qt edges will be RV (good) and FD (bad), fr=1: +1+0+0(+2)
        - R2 U' F2 U // no good
- On inverse, with the premove U: no variants with lower bound small enough.
- 1 more near-miss HTR
    - (U2 R2 U' L2 B2 U')
        - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - (L2 U F2 U2 B2 L2 U') // no good

Skeleton #6 based on corner solution U2 F2 U' L2 D' F2 D L2 U2 B2 U' R2. L=12, 2 spare moves. RD corners on normal, FV corners on inverse.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution U R2 U' R2 U R2 U' R2 U D R2. L=11, 3 spare moves. FD corners on normal.

- U L2 D' L2 U R2 U'
    - After L2, 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
        - L2 U' F2 L2 B2 D // no good
- 1 more near-miss HTR
    - U R2 U' L2 D R2 D'
        - After L2, 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
            - L2 U' R2 F2 R2 U // no good

Skeleton #8 based on corner solution U R2 U' R2 U R2 U' R2 U D R2. L=11, 3 spare moves. RD corners on normal.

- No variants with lower bound small enough.

Optimal is 13. Found 14 on skeleton #1.

### 2c4, scramble 4

`R' U' F R2 F R2 B2 L2 F L2 B' L2 R2 D2 F2 U F R' D' B D2 B' F' R' U' F`

2c4 0e, goal 14.

Skeleton #1 based on corner solution B2 D' B2 D B2 D' B2 D' R2 U2 F2. L=11, 3 spare moves. DD corners on normal, FD corners on inverse.

- B2 D' F2 D
    - After L2, 1qt edges will be FD (good) and RD (good): +0+0+0(+2)
        - L2 U' R2 U' // no good
- 35 more near-miss HTRs
    - (B2 L2 U2 L2 U' B2 U)
        - After (L2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (L2 U' B2 U) // no good
    - (B2 L2 U2 R2 D' F2 D)
        - After (L2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (L2 U' R2 U) // no good
    - (B2 R2 U2 L2 U' F2 U)
        - After (R2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (R2 U' F2 U) // no good
    - (B2 R2 U2 R2 D' B2 D)
        - After (R2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (R2 U' L2 U) // no good
    - (B2 U2 L2 U B2 U')
        - After (L2 U2 L2), 1qt edges will be FD (good) and RD (good): +0+2+0(+1)
            - (L2 U2 L2 U B2 U) // no good
    - (B2 U2 L2 U B2 U)
        - After (L2), 1qt edges will be FD (good) and RD (good): +0+0+2(+1)
            - (L2 U F2 U2 B2 U') // no good
    - (B2 U2 R2 D F2 D')
        - After (L2 U2 R2), 1qt edges will be FD (good) and RD (good): +0+2+0(+1)
            - (L2 U2 R2 U R2 U) // no good
    - (B2 U2 R2 D F2 D)
        - After (L2), 1qt edges will be FD (good) and RD (good): +0+0+2(+1)
            - (L2 U L2 U2 R2 U') // no good
    - (F2 L2 U2 L2 D' B2 D)
        - After (R2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (R2 U' L2 U) // no good
    - (F2 L2 U2 R2 U' F2 U)
        - After (R2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (R2 U' F2 U) // no good
    - (F2 R2 U2 L2 D' F2 D)
        - After (L2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (L2 U' R2 U) // no good
    - (F2 R2 U2 R2 U' B2 U)
        - After (L2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (L2 U' B2 U) // no good
    - (F2 U2 L2 D F2 D')
        - After (L2 U2 R2), 1qt edges will be FD (good) and RD (good): +0+2+0(+1)
            - (L2 U2 R2 U R2 U) // no good
    - (F2 U2 L2 D F2 D)
        - After (L2), 1qt edges will be FD (good) and RD (good): +0+0+2(+1)
            - (L2 U L2 U2 R2 U') // no good
    - (F2 U2 R2 U B2 U')
        - After (L2 U2 L2), 1qt edges will be FD (good) and RD (good): +0+2+0(+1)
            - (L2 U2 L2 U B2 U) // no good
    - (F2 U2 R2 U B2 U)
        - After (L2), 1qt edges will be FD (good) and RD (good): +0+0+2(+1)
            - (L2 U B2 U2 B2 U') // no good
    - (L2 U2 B2 U F2 R2 U)
        - After (B2), 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
            - (B2 U' F2 R2 U) // no good
    - (L2 U2 B2 U L2 U')
        - After (B2), 1qt edges will be FV (bad) and RD (good): +0+0+0(+3)
            - (B2 U L2 U) // no good
    - (L2 U2 F2 D F2 L2 U)
        - After (R2), 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
            - (R2 U' B2 R2 U) // no good
    - (L2 U2 F2 D R2 D')
        - After (B2), 1qt edges will be FV (bad) and RD (good): +0+0+0(+3)
            - (B2 U F2 U) // no good
    - (R2 U2 B2 D F2 L2 U)
        - After (R2), 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
            - (R2 U' F2 L2 D) // no good
    - (R2 U2 B2 D R2 D')
        - After (B2), 1qt edges will be FV (bad) and RD (good): +0+0+0(+3)
            - (B2 U F2 U) // no good
    - (R2 U2 F2 U F2 R2 U)
        - After (B2), 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
            - (B2 U' B2 L2 D) // no good
    - (R2 U2 F2 U L2 U')
        - After (B2), 1qt edges will be FV (bad) and RD (good): +0+0+0(+3)
            - (B2 U L2 U) // no good
    - B2 D' B2 D
        - After L2 B2, 1qt edges will be FV (good) and RD (good): +0+1+2(+0)
            - L2 B2 U' B2 U2 B2 U' // no good
    - B2 D' B2 D'
        - After B2 U2 R2 F2, 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
            - B2 U2 R2 F2 U' B2 U' // no good
    - B2 D' R2 B2 U'
        - After F2, 1qt edges will be FD (good) and RV (good): +1+0+1(+0)
            - F2 U R2 B2 D // no good
    - F2 U' B2 U
        - After R2 B2, 1qt edges will be FV (good) and RD (good): +0+1+2(+0)
            - R2 B2 U' R2 U2 R2 U // no good
    - F2 U' B2 U'
        - After B2 U2 R2 B2, 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
            - B2 U2 R2 B2 U' R2 U' // no good
    - F2 U' F2 U
        - After R2, 1qt edges will be FD (good) and RD (good): +0+0+0(+2)
            - R2 U' F2 U' // no good
    - F2 U' L2 B2 U'
        - After R2, 1qt edges will be FD (good) and RV (good): +1+0+1(+0)
            - R2 U L2 B2 U // no good
    - L2 B2 D R2 D'
        - After B2, 1qt edges will be FV (good) and RD (good): +1+0+2(+0)
            - B2 U' F2 U2 F2 U' // no good
    - L2 F2 U L2 U'
        - After B2, 1qt edges will be FV (good) and RD (good): +1+0+2(+0)
            - B2 U' R2 U2 L2 U' // no good
    - R2 B2 D L2 D'
        - After F2, 1qt edges will be FV (good) and RD (good): +1+0+2(+0)
            - F2 U' F2 U2 B2 U // no good
    - R2 F2 U R2 U'
        - After F2, 1qt edges will be FV (good) and RD (good): +1+0+2(+0)
            - F2 U' L2 U2 R2 U' // no good

Skeleton #2 based on corner solution B2 D F2 D' R2 U L2 U' F2 R2 U2. L=10, 4 spare moves. FV corners on normal, FD corners on inverse.

- B2 D B2 D'
    - After R2 B2, 1qt edges will be FV (good) and RD (bad), fr=1: +0+1+0(+2)
        - R2 B2 U' B2 U' // no good
- **B2 D L2 B2 U**
    - After F2, 1qt edges will be FD (bad) and RV (good), fr=1: +1+0+1(+2)
        - **F2 U' R2 F2 U L2 D2 F2 L2 // 14**
- 21 more near-miss HTRs
    - (B2 U2 B2 D L2 D)
        - After (B2), 1qt edges will be FV (bad) and RH (good): +1+0+0(+3)
            - (B2 U' F2 U') // no good
    - (B2 U2 F2 U R2 U)
        - After (B2), 1qt edges will be FV (bad) and RH (good): +1+0+0(+3)
            - (B2 U' R2 U') // no good
    - (F2 U2 B2 D R2 D)
        - After (F2), 1qt edges will be FV (bad) and RH (good): +1+0+0(+3)
            - (F2 U' B2 U') // no good
    - (F2 U2 F2 U L2 U)
        - After (F2), 1qt edges will be FV (bad) and RH (good): +1+0+0(+3)
            - (F2 U' L2 U') // no good
    - (U2 B2 D' B2 L2 U')
        - After (R2), 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - (R2 U' L2 U2 F2 R2 U') // no good
    - (U2 F2 U' B2 R2 U')
        - After (F2), 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - (F2 U' R2 U2 F2 L2 D') // no good
    - B2 D B2 D
        - After R2 L2 U2 F2, 1qt edges will be FV (good) and RH (good), fr=1: +0+3+0(+1)
            - R2 L2 U2 F2 U F2 U // no good
    - B2 D L2 B2 U
        - After B2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+1(+1)
            - B2 U' B2 L2 D // no good
    - B2 D L2 F2 U
        - After R2, 1qt edges will be FH (bad) and RH (good), fr=1: +1+0+1(+2)
            - R2 U' B2 R2 U // no good
    - F2 U B2 U
        - After R2 L2 U2 B2, 1qt edges will be FV (good) and RH (good), fr=1: +0+3+0(+1)
            - R2 L2 U2 B2 U R2 U // no good
    - F2 U B2 U'
        - After L2 B2, 1qt edges will be FV (good) and RD (bad), fr=1: +0+1+0(+2)
            - L2 B2 U' L2 U' // no good
    - F2 U R2 B2 U
        - After R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+1(+1)
            - R2 U' F2 L2 D // no good
    - F2 U R2 F2 U
        - After B2, 1qt edges will be FH (bad) and RH (good), fr=1: +1+0+1(+2)
            - B2 U' F2 R2 U' // no good
    - L2 B2 D' L2 D
        - After F2 L2, 1qt edges will be FV (good) and RH (good): +1+1+2(+0)
            - F2 L2 U' R2 U2 L2 U // no good
    - L2 B2 D' R2 D
        - After F2, 1qt edges will be FV (good) and RD (bad), fr=1: +1+0+0(+2)
            - F2 U' B2 U' // no good
    - L2 F2 U' L2 U
        - After F2, 1qt edges will be FV (good) and RD (bad), fr=1: +1+0+0(+2)
            - F2 U' L2 U' // no good
    - L2 F2 U' R2 U
        - After F2 R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - F2 R2 U F2 U // no good
    - R2 B2 D' L2 D
        - After B2, 1qt edges will be FV (good) and RD (bad), fr=1: +1+0+0(+2)
            - B2 U' F2 U' // no good
    - R2 B2 D' R2 D
        - After B2 R2, 1qt edges will be FV (good) and RH (good): +1+1+2(+0)
            - B2 R2 U' R2 U2 R2 U // no good
    - R2 F2 U' L2 U
        - After B2 L2, 1qt edges will be FV (good) and RH (good): +1+1+2(+0)
            - B2 L2 U' F2 U2 B2 U // no good
    - R2 F2 U' R2 U
        - After B2, 1qt edges will be FV (good) and RD (bad), fr=1: +1+0+0(+2)
            - B2 U' R2 U' // no good

Skeleton #3 based on corner solution U2 B2 U' B2 U L2 U' B2 U F2 R2 U2. L=11, 3 spare moves. FV corners on normal, FV corners on inverse.

- U2 B2 U' B2 U
    - After L2, 1qt edges will be FH (bad) and RV (good), fr=1: +0+0+0(+2)
        - L2 U' B2 U // no good
- 33 more near-miss HTRs
    - (B2 U2 B2 D' L2 D')
        - After (F2), 1qt edges will be FV (good) and RH (good): +1+0+2(+0)
            - (F2 U R2 L2 F2 D') // no good
    - (B2 U2 F2 U' R2 U')
        - After (F2), 1qt edges will be FV (good) and RH (good): +1+0+0(+0)
            - (F2 U R2 U') // no good
    - (F2 U2 B2 D' R2 D')
        - After (B2), 1qt edges will be FV (good) and RH (good): +1+0+0(+0)
            - (B2 U F2 U') // no good
    - (F2 U2 F2 U' L2 U')
        - After (B2), 1qt edges will be FV (good) and RH (good): +1+0+0(+0)
            - (B2 U L2 U') // no good
    - (U2 B2 D F2 R2 U)
        - After (F2), 1qt edges will be FV (good) and RH (good), fr=1: +1+0+1(+1)
            - (F2 U' B2 L2 U) // no good
    - (U2 B2 D L2 D')
        - After (B2 L2), 1qt edges will be FV (good) and RV (good), fr=1: +0+1+0(+2)
            - (B2 L2 U' L2 U') // no good
    - (U2 B2 D R2 D')
        - After (B2), 1qt edges will be FV (good) and RH (good), fr=1: +0+0+0(+1)
            - (B2 U F2 U) // no good
    - (U2 B2 D R2 D)
        - After (B2 U2 F2), 1qt edges will be FV (good) and RH (good): +0+2+0(+0)
            - (B2 U2 F2 U' F2 U') // no good
    - (U2 F2 U F2 L2 U)
        - After (L2), 1qt edges will be FV (good) and RH (good), fr=1: +1+0+1(+1)
            - (L2 U' F2 L2 U) // no good
    - (U2 F2 U L2 U')
        - After (B2), 1qt edges will be FV (good) and RH (good), fr=1: +0+0+0(+1)
            - (B2 U L2 U) // no good
    - (U2 F2 U L2 U)
        - After (B2 U2 B2), 1qt edges will be FV (good) and RH (good): +0+2+0(+0)
            - (B2 U2 B2 U' L2 U') // no good
    - (U2 F2 U R2 U')
        - After (B2 R2), 1qt edges will be FV (good) and RV (good), fr=1: +0+1+0(+2)
            - (B2 R2 U' B2 U') // no good
    - (U2 L2 B2 D' B2 D)
        - After (L2 B2), 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - (L2 B2 U B2 U) // no good
    - (U2 L2 B2 D' F2 D)
        - After (L2), 1qt edges will be FH (bad) and RH (good), fr=1: +1+0+0(+2)
            - (L2 U' R2 U) // no good
    - (U2 L2 F2 U' B2 U)
        - After (R2 B2), 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - (R2 B2 U R2 U) // no good
    - (U2 L2 F2 U' F2 U)
        - After (R2), 1qt edges will be FH (bad) and RH (good), fr=1: +1+0+0(+2)
            - (R2 U' F2 U) // no good
    - (U2 R2 B2 D' B2 D)
        - After (R2), 1qt edges will be FH (bad) and RH (good), fr=1: +1+0+0(+2)
            - (R2 U' L2 U) // no good
    - (U2 R2 B2 D' F2 D)
        - After (R2 F2), 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - (R2 F2 U F2 U) // no good
    - (U2 R2 F2 U' B2 U)
        - After (L2), 1qt edges will be FH (bad) and RH (good), fr=1: +1+0+0(+2)
            - (L2 U' B2 U) // no good
    - (U2 R2 F2 U' F2 U)
        - After (L2 F2), 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - (L2 F2 U L2 U) // no good
    - U2 B2 U' F2 U
        - After L2 F2, 1qt edges will be FV (good) and RV (good), fr=1: +0+1+0(+2)
            - L2 F2 U L2 U // no good
    - U2 B2 U' R2 F2 U'
        - After R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+1(+1)
            - R2 U F2 R2 U' // no good
    - U2 F2 D' B2 D
        - After R2, 1qt edges will be FH (bad) and RV (good), fr=1: +0+0+0(+2)
            - R2 U' L2 U // no good
    - U2 F2 D' F2 D
        - After R2 F2, 1qt edges will be FV (good) and RV (good), fr=1: +0+1+0(+2)
            - R2 F2 U F2 U // no good
    - U2 F2 D' L2 F2 U'
        - After F2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+1(+1)
            - F2 U F2 L2 D' // no good
    - U2 L2 B2 U L2 U'
        - After B2, 1qt edges will be FV (good) and RV (good), fr=1: +1+0+0(+2)
            - B2 U L2 U // no good
    - U2 L2 B2 U R2 U'
        - After B2 R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - B2 R2 U' B2 U' // no good
    - U2 L2 F2 D L2 D'
        - After B2 L2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - B2 L2 U' L2 U' // no good
    - U2 L2 F2 D R2 D'
        - After B2, 1qt edges will be FV (good) and RV (good), fr=1: +1+0+0(+2)
            - B2 U F2 U // no good
    - U2 R2 B2 U L2 U'
        - After F2 L2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - F2 L2 U' F2 U' // no good
    - U2 R2 B2 U R2 U'
        - After F2, 1qt edges will be FV (good) and RV (good), fr=1: +1+0+0(+2)
            - F2 U R2 U // no good
    - U2 R2 F2 D L2 D'
        - After F2, 1qt edges will be FV (good) and RV (good), fr=1: +1+0+0(+2)
            - F2 U B2 U // no good
    - U2 R2 F2 D R2 D'
        - After F2 R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - F2 R2 U' R2 U' // no good

Skeleton #4 based on corner solution U2 B2 U B2 U' R2 U B2 U R2 U2 F2. L=12, 2 spare moves. DD corners on normal, FV corners on inverse.

- U2 B2 U F2 U'
    - After R2 F2, 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
        - R2 F2 U' R2 U // no good
- 9 more near-miss HTRs
    - (L2 U2 B2 U' R2 U)
        - After (F2 R2), 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
            - (F2 R2 U F2 U') // no good
    - (L2 U2 F2 D' L2 D)
        - After (F2 L2), 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
            - (F2 L2 U L2 U') // no good
    - (R2 U2 B2 D' L2 D)
        - After (F2 L2), 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
            - (F2 L2 U L2 U') // no good
    - (R2 U2 F2 U' R2 U)
        - After (F2 R2), 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
            - (F2 R2 U F2 U') // no good
    - U2 F2 D F2 D'
        - After L2 F2, 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
            - L2 F2 U' F2 U // no good
    - U2 L2 B2 U' L2 U
        - After F2, 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - F2 U' L2 U // no good
    - U2 L2 F2 D' R2 D
        - After F2, 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - F2 U' B2 U // no good
    - U2 R2 B2 U' R2 U
        - After B2, 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - B2 U' R2 U // no good
    - U2 R2 F2 D' L2 D
        - After B2, 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - B2 U' F2 U // no good

Skeleton #5 based on corner solution U2 B2 U L2 U2 B2 U' B2 U B2 U' F2 R2. L=12, 2 spare moves. FD corners on normal, FV corners on inverse.

- U2 B2 U' R2 F2 U2 B2 U'
    - After B2, 1qt edges will be FD (good) and RH (good): +1+0+1(+0)
        - B2 U' F2 R2 U' // no good
- 3 more near-miss HTRs
    - (B2 U' B2 L2 U')
        - After (L2), 1qt edges will be FV (good) and RH (good): +1+0+1(+0)
            - (L2 U' B2 U2 F2 R2 D') // no good
    - (F2 U' L2 B2 U')
        - After (L2), 1qt edges will be FV (good) and RH (good): +1+0+1(+0)
            - (L2 U' R2 U2 R2 F2 D') // no good
    - U2 F2 D' L2 F2 U2 F2 U'
        - After R2, 1qt edges will be FD (good) and RH (good): +1+0+1(+0)
            - R2 U' F2 L2 D' // no good

Skeleton #6 based on corner solution B2 D B2 U2 L2 U' F2 U' B2 D F2 L2. L=11, 3 spare moves. FD corners on normal, FD corners on inverse.

- B2 D L2 F2 U2 F2 U
    - After B2, 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
        - B2 U R2 B2 U // no good
- **(F2 U B2 L2 U)**
    - After (B2), 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
        - **(B2 U R2 U2 L2 B2 U B2 L2) // 14**
- 3 more near-miss HTRs
    - (B2 U R2 F2 U)
        - After (F2), 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
            - (F2 U F2 U2 B2 L2 D') // no good
    - (F2 U B2 L2 U)
        - After (B2), 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
            - (B2 U R2 U2 R2 F2 D') // no good
    - F2 U R2 F2 U2 B2 U
        - After L2, 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
            - L2 U R2 F2 U' // no good

Skeleton #7 based on corner solution B2 D' B2 D B2 D' B2 D' R2 U D L2. L=12, 2 spare moves. FD corners on normal.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution B2 D' B2 D B2 D' B2 D' R2 D U R2. L=12, 2 spare moves. RD corners on normal.

- No variants with lower bound small enough.

Hard to find solutions:

Skeleton #24 based on corner solution U R2 U F2 D B2 D' R2 U F2 U' R2 U2 F2. L=14, 0 spare moves. DD corners on normal, HH corners on inverse.

- **U R2 U F2 D B2 D'**
    - After R2, 1qt edges will be FD (good) and RV (good): +0+0+0(+0)
        - **R2 U F2 U' L2 D2 F2 // 14**
- **U (F2 U2 R2 D L2 D' L2 U)**
    - After (L2), 1qt edges will be RD (good) and FH (good): +0+0+0(+0)
        - **(L2 U' B2 U' L2) // 14**

Skeleton #38 based on corner solution B2 D' B2 D' F2 U F2 U' L2 U' B2 U L2 U2. L=14, 0 spare moves. RV corners on normal.

- **B2 D' F2 D' L2 U B2 U'**
    - After F2, 1qt edges will be RV (good) and FH (good): +0+0+0(+0)
        - **F2 U' F2 U R2 U2 // 14**

Optimal is 14. Found 14 on skeleton #2.

### 2c4, scramble 5

`R' U' F L U2 R L2 F' L B' D L F2 R2 U2 L' U2 L' B2 R' U2 L' B R' U' F`

2c4 2e, goal 14.

Skeleton #1 based on corner solution F2 U' R2 U B2 D' F2 D' R2 B2 U2. L=10, 4 spare moves. RV corners on normal, FD corners on inverse.

- L2 F2 U F2 U'
    - After R2 B2, 1qt edges will be RV (good) and FH (good): +1+1+2(+0)
        - R2 B2 U F2 U2 F2 U // no good
- 9 more near-miss HTRs
    - (L2 U2 R2 D F2 D')
        - After (L2 B2), 1qt edges will be FD (good) and RD (good): +1+1+0(+1)
            - (L2 B2 U' R2 U) // no good
    - (R2 U2 L2 U B2 U')
        - After (L2), 1qt edges will be FV (bad) and RH (good): +1+0+0(+3)
            - (L2 U L2 U') // no good
    - (R2 U2 L2 U F2 U')
        - After (R2 F2), 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
            - (R2 F2 U' F2 R2 U') // no good
    - (U2 F2 L2 U R2 U')
        - After (R2 U2 L2), 1qt edges will be FD (good) and RH (good): +1+2+1(+0)
            - (R2 U2 L2 U R2 B2 D') // no good
    - (U2 F2 L2 U R2 U)
        - After (L2), 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - (L2 U R2 B2 U2 L2 D) // no good
    - (U2 L2 U' F2 U')
        - After (R2), 1qt edges will be FD (good) and RH (good), fr=1: +0+0+0(+3)
            - (R2 U R2 U) // no good
    - (U2 L2 U' F2 U)
        - After (L2 U2 R2), 1qt edges will be FD (good) and RH (good): +0+2+0(+0)
            - (L2 U2 R2 U' L2 U') // no good
    - (U2 R2 D' B2 D)
        - After (F2 R2 U2 L2 B2), 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - (F2 R2 U2 L2 B2 U' F2 U') // no good
    - (U2 R2 D' F2 D)
        - After (L2 B2 U2 R2), 1qt edges will be FD (good) and RD (good): +0+3+0(+1)
            - (L2 B2 U2 R2 U R2 U) // no good

Skeleton #2 based on corner solution F2 U R2 U' F2 U R2 U F2 U2. L=10, 4 spare moves. FV corners on normal, FD corners on inverse.

- F2 U L2 U'
    - After B2 L2, 1qt edges will be FV (good) and RH (good): +0+1+2(+0)
        - B2 L2 U' B2 R2 L2 D' // no good
- **(U2 B2 U' L2 U')**
    - After (F2 R2), 1qt edges will be FH (bad) and RH (good): +0+1+0(+3)
        - **(F2 R2 U' L2 U L2 F2 L2 B2) // 14**
    - After (R2 F2 R2 F2), 1qt edges will be FD (good) and RD (good): +0+3+0(+1)
        - **(R2 F2 R2 F2 U' L2 U B2 R2) // 14**
- 13 more near-miss HTRs
    - (U2 B2 U' L2 U')
        - After (L2 F2 B2), 1qt edges will be FD (good) and RH (good): +0+2+2(+0)
            - (L2 F2 B2 U F2 R2 L2 D) // no good
    - (U2 B2 U' R2 U')
        - After (B2 L2 B2 L2), 1qt edges will be FD (good) and RD (good): +0+3+0(+1)
            - (B2 L2 B2 L2 U' L2 U') // no good
    - (U2 F2 D' B2 L2 D)
        - After (L2), 1qt edges will be FV (bad) and RD (good): +1+0+0(+3)
            - (L2 U' F2 U') // no good
    - (U2 F2 D' F2 L2 U)
        - After (B2), 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
            - (B2 U' L2 F2 D') // no good
    - (U2 F2 D' L2 D')
        - After (L2 B2 R2 F2 R2), 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - (L2 B2 R2 F2 R2 U R2 U) // no good
    - (U2 F2 D' L2 D)
        - After (B2 R2 B2 U2 L2), 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - (B2 R2 B2 U2 L2 U' F2 U) // no good
    - (U2 L2 B2 U B2 U)
        - After (B2), 1qt edges will be FD (good) and RV (bad): +1+0+0(+3)
            - (B2 U' B2 U) // no good
    - (U2 R2 F2 D B2 U)
        - After (F2), 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - (F2 U' F2 B2 R2 F2 D) // no good
    - B2 D F2 L2 D
        - After R2, 1qt edges will be FV (good) and RV (good): +1+0+2(+1)
            - R2 U' B2 R2 L2 D' // no good
    - F2 U B2 R2 D
        - After L2 B2, 1qt edges will be FV (good) and RH (good): +1+1+2(+0)
            - L2 B2 U R2 F2 B2 D // no good
    - F2 U F2 R2 U
        - After B2 R2, 1qt edges will be FV (good) and RH (good): +1+1+1(+0)
            - B2 R2 U F2 L2 U' // no good
    - F2 U L2 U
        - After R2 U2 F2 R2, 1qt edges will be FV (good) and RH (good), fr=1: +0+3+0(+1)
            - R2 U2 F2 R2 U L2 U // no good
    - R2 B2 D' F2 D
        - After L2 F2 B2, 1qt edges will be FV (good) and RV (good): +1+2+0(+1)
            - L2 F2 B2 U' F2 U' // no good

Skeleton #3 based on corner solution R2 U2 F2 D F2 D' F2 U L2 U F2 R2 U2. L=12, 2 spare moves. FV corners on normal, DD corners on inverse.

- R2 U2 F2 D F2 D'
    - After R2 L2 B2, 1qt edges will be FV (good) and RH (good): +0+2+0(+0)
        - R2 L2 B2 U B2 U // no good
- 3 more near-miss HTRs
    - (B2 U2 F2 D' L2 U)
        - After (R2), 1qt edges will be FV (good) and RD (good): +1+0+1(+0)
            - (R2 U' B2 L2 D) // no good
    - (U2 F2 D R2 D)
        - After (R2), 1qt edges will be FD (good) and RD (good): +0+0+0(+2)
            - (R2 U' B2 U') // no good
    - L2 U2 F2 U L2 B2 D
        - After R2, 1qt edges will be FV (good) and RH (good): +1+0+0(+0)
            - R2 U' B2 U // no good

Skeleton #4 based on corner solution R2 U2 F2 D F2 U2 R2 U' F2 D' R2 F2 U'. L=12, 2 spare moves. HH corners on normal, DD corners on inverse.

- (U) L2 U2 B2 D
    - After R2 B2 U2 B2, 1qt edges will be RD (good) and FD (good): +0+1+0(+1)
        - R2 B2 U2 B2 U B2 U // no good
- 3 more near-miss HTRs
    - (U F2 L2 U)
        - After (L2), 1qt edges will be FV (good) and RD (good): +1+0+0(+0)
            - (L2 U L2 U2 F2 U') // no good
    - (U) R2 U2 B2 U'
        - After B2 R2 U2 R2, 1qt edges will be RD (good) and FD (good): +0+1+0(+1)
            - B2 R2 U2 R2 U' R2 U // no good
    - R2 U2 F2 D R2 B2 U2 B2 U
        - After B2, 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - B2 U L2 U' // no good

Skeleton #5 based on corner solution B2 D B2 U2 L2 U' R2 U F2 L2 D. L=10, 4 spare moves. HH corners on normal, FD corners on inverse.

- (U') F2 U
    - After L2 U2 F2, 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
        - L2 U2 F2 U' F2 R2 F2 L2 U // no good
- 20 more near-miss HTRs
    - (U' F2 U')
        - After (R2 B2 U2 R2), 1qt edges will be FD (good) and RH (good): +0+3+1(+0)
            - (R2 B2 U2 R2 U B2 R2 U2 R2 D') // no good
    - (U' F2 U)
        - After (B2 L2 F2 L2), 1qt edges will be FD (good) and RH (good): +0+3+1(+0)
            - (B2 L2 F2 L2 U' B2 U2 F2 R2 D) // no good
    - (U') F2 U'
        - After F2 U2 L2, 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
            - F2 U2 L2 U F2 R2 F2 L2 U // no good
    - (U') L2 B2 D
        - After F2 L2 U2 R2, 1qt edges will be FD (good) and RH (good): +1+1+0(+0)
            - F2 L2 U2 R2 U F2 U // no good
    - (U') L2 B2 D'
        - After L2 B2 U2 B2, 1qt edges will be FD (good) and RH (good): +1+1+2(+0)
            - L2 B2 U2 B2 U' F2 R2 L2 D // no good
    - (U') L2 F2 D
        - After B2 R2 U2 L2, 1qt edges will be FD (good) and RH (good), fr=1: +1+1+0(+2)
            - B2 R2 U2 L2 U B2 U' // no good
    - (U') L2 F2 D'
        - After L2 U2 F2 R2 L2, 1qt edges will be FD (good) and RH (good): +1+2+0(+0)
            - L2 U2 F2 R2 L2 U F2 U // no good
    - (U') R2 B2 U
        - After R2 F2 U2 B2, 1qt edges will be FD (good) and RH (good): +1+1+2(+0)
            - R2 F2 U2 B2 U L2 F2 B2 D // no good
    - (U') R2 B2 U'
        - After B2 R2 U2 R2, 1qt edges will be FD (good) and RH (good): +1+1+0(+0)
            - B2 R2 U2 R2 U' R2 U' // no good
    - (U') R2 F2 U
        - After R2 U2 F2 R2 L2, 1qt edges will be FD (good) and RH (good): +1+2+0(+0)
            - R2 U2 F2 R2 L2 U' R2 U // no good
    - (U') R2 F2 U'
        - After F2 L2 U2 L2, 1qt edges will be FD (good) and RH (good): +1+1+2(+0)
            - F2 L2 U2 L2 U R2 U2 L2 U' // no good
    - B2 D B2 L2 U2 R2 U
        - After F2, 1qt edges will be RD (bad) and FH (good): +1+0+0(+3)
            - F2 U R2 U // no good
    - B2 D' B2 U2 F2 R2 U'
        - After B2, 1qt edges will be RD (bad) and FH (good): +1+0+0(+3)
            - B2 U L2 U // no good
    - F2 U B2 U2 L2 U'
        - After B2, 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - B2 U' F2 L2 U2 F2 U // no good
    - F2 U L2 U2 F2 U'
        - After B2 R2 F2 R2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - B2 R2 F2 R2 U L2 U' // no good
    - F2 U R2 U2 B2 D'
        - After L2 F2 L2 B2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - L2 F2 L2 B2 U F2 U' // no good
    - F2 U R2 U2 L2 F2 U
        - After R2 L2 B2, 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - R2 L2 B2 U F2 U' // no good
    - F2 U' B2 U2 R2 D
        - After R2 B2 R2 F2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - R2 B2 R2 F2 U B2 U' // no good
    - F2 U' F2 U2 L2 U
        - After B2 R2 F2 R2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - B2 R2 F2 R2 U L2 U' // no good
    - F2 U' L2 U2 B2 U
        - After B2, 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - B2 U' F2 L2 U2 F2 U // no good

Skeleton #6 based on corner solution R2 U2 F2 D' B2 D L2 U' F2 U' R2 U2. L=12, 2 spare moves. RV corners on normal, DD corners on inverse.

- F2 U2 R2 D' R2 U'
    - After L2, 1qt edges will be RV (good) and FH (good): +0+0+1(+0)
        - L2 U F2 L2 U // no good
- 5 more near-miss HTRs
    - (U2 F2 R2 D' L2 D')
        - After (B2), 1qt edges will be FV (good) and RD (good): +1+0+0(+0)
            - (B2 U R2 U') // no good
    - (U2 L2 U L2 B2 U')
        - After (L2), 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - (L2 U L2 U) // no good
    - F2 U2 L2 U' B2 R2 D
        - After B2, 1qt edges will be RV (good) and FH (good): +1+0+0(+0)
            - B2 U' F2 U // no good
    - L2 U2 F2 U' B2 U'
        - After R2 U2 R2, 1qt edges will be RV (good) and FH (good): +0+2+0(+0)
            - R2 U2 R2 U R2 U // no good
    - U2 R2 U2 F2 D L2 U'
        - After R2, 1qt edges will be RV (good) and FH (good): +1+0+1(+0)
            - R2 U B2 R2 U // no good

Skeleton #7 based on corner solution F2 U' B2 D U B2 D B2 U' L2 U. L=11, 3 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution F2 U R2 D U L2 D' F2 U' R2 U. L=11, 3 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Optimal is 14. Found 14 on skeleton #2.

### 2c4, scramble 6

`R' U' F U2 R' U F B' U2 B D' B U2 L2 D2 R2 L2 F' D2 R2 B L2 F' R' U' F`

2c4 4e, goal 14.

Skeleton #1 based on corner solution U L2 U B2 U' B2 U R2. L=8, 6 spare moves. RD corners on normal, HH corners on inverse.

- U L2 U
    - After R2 F2 L2 F2 L2, 1qt edges will be RD (good) and FH (good): +0+4+2(+0)
        - R2 F2 L2 F2 L2 U' F2 B2 L2 D' // no good
- **(L2 D' B2 R2 U')**
    - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
        - **(L2 U L2 B2 D' B2 L2 R2 F2) // 14**
- 30 more near-miss HTRs
    - (B2 L2 D F2 U')
        - After (L2 B2 L2 F2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (L2 B2 L2 F2 U' L2 U) // no good
    - (B2 R2 U B2 D')
        - After (L2 U2 F2 L2 B2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (L2 U2 F2 L2 B2 U B2 U) // no good
    - (F2 L2 D B2 U')
        - After (R2 F2 R2 B2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (R2 F2 R2 B2 U' R2 U') // no good
    - (F2 R2 U F2 D')
        - After (R2 U2 B2 R2 F2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (R2 U2 B2 R2 F2 U F2 U) // no good
    - (L2 D' B2 L2 U')
        - After (F2), 1qt edges will be RD (bad) and FH (good): +1+0+1(+3)
            - (F2 U L2 F2 U') // no good
    - (L2 D' B2 R2 U')
        - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - (L2 U R2 F2 U) // no good
    - (L2 D' B2 R2 U)
        - After (F2 B2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - (F2 B2 U2 R2 U L2 B2 D) // no good
    - (L2 D' L2 D')
        - After (B2 R2 B2 U2 R2), 1qt edges will be RH (good) and FH (good): +0+4+0(+0)
            - (B2 R2 B2 U2 R2 U F2 U) // no good
    - (L2 D' L2 D)
        - After (R2 F2 R2 F2 L2), 1qt edges will be RH (good) and FH (good): +0+4+0(+0)
            - (R2 F2 R2 F2 L2 U' B2 U') // no good
    - (L2 D' R2 D')
        - After (R2 L2 U2 F2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+5+0(+0)
            - (R2 L2 U2 F2 B2 R2 U' L2 U') // no good
    - (L2 D' R2 D)
        - After (R2), 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - (R2 U R2 L2 U2 B2 D') // no good
    - (R2 U' L2 U)
        - After (F2 U2 F2 R2 B2), 1qt edges will be RH (good) and FH (good): +0+4+1(+0)
            - (F2 U2 F2 R2 B2 U' F2 R2 D) // no good
    - (R2 U' R2 U)
        - After (R2 U2 L2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+4+1(+0)
            - (R2 U2 L2 B2 R2 U' F2 L2 U) // no good
    - U (B2 L2 U')
        - After (R2 B2 L2 U2 B2), 1qt edges will be RD (good) and FH (good): +1+4+1(+0)
            - (R2 B2 L2 U2 B2 U F2 L2 D) // no good
    - U (F2 L2 D')
        - After (F2 L2 B2 U2 B2 R2), 1qt edges will be RD (good) and FH (good): +1+5+0(+0)
            - (F2 L2 B2 U2 B2 R2 U' R2 U) // no good
    - U (F2 L2 D)
        - After (R2 B2), 1qt edges will be RD (good) and FH (good): +1+1+4(+0)
            - (R2 B2 U R2 F2 B2 R2 B2 U) // no good
    - U (F2 R2 U')
        - After (R2 L2 U2 L2 B2), 1qt edges will be RD (good) and FH (good): +1+4+1(+0)
            - (R2 L2 U2 L2 B2 U F2 L2 D) // no good
    - U (F2 R2 U)
        - After (L2 F2 R2 L2), 1qt edges will be RD (good) and FH (good): +1+3+1(+0)
            - (L2 F2 R2 L2 U R2 B2 U) // no good
    - U (L2 D')
        - After (L2 U2 F2 R2 B2), 1qt edges will be RD (good) and FH (good): +0+4+2(+0)
            - (L2 U2 F2 R2 B2 U L2 F2 B2 D) // no good
    - U (L2 D)
        - After (F2 L2 U2 F2), 1qt edges will be RD (good) and FV (bad), fr=1: +0+3+0(+3)
            - (F2 L2 U2 F2 U R2 U) // no good
    - U (R2 U')
        - After (R2), 1qt edges will be RD (good) and FD (good): +0+0+5(+1)
            - (R2 U' F2 U2 F2 L2 U2 L2 D') // no good
    - U (R2 U)
        - After (R2 U2 R2), 1qt edges will be RD (good) and FD (good): +0+2+3(+1)
            - (R2 U2 R2 U L2 U2 F2 L2 D') // no good
    - U B2 L2 U
        - After B2 L2 U2 B2, 1qt edges will be RD (good) and FH (good): +1+3+2(+0)
            - B2 L2 U2 B2 U' B2 U2 B2 U // no good
    - U B2 L2 U'
        - After R2 U2 B2 L2 F2, 1qt edges will be RD (good) and FD (good): +1+4+0(+1)
            - R2 U2 B2 L2 F2 U F2 U // no good
    - U B2 R2 U
        - After B2 U2 B2, 1qt edges will be RD (good) and FH (good): +1+2+3(+0)
            - B2 U2 B2 U L2 B2 U2 L2 U // no good
    - U B2 R2 U'
        - After B2, 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
            - B2 U F2 B2 R2 B2 D' // no good
    - U F2 R2 D
        - After L2 U2 L2, 1qt edges will be RD (good) and FD (good): +1+2+2(+1)
            - L2 U2 L2 U B2 U2 B2 U' // no good
    - U F2 R2 D'
        - After R2, 1qt edges will be RD (good) and FD (good): +1+0+2(+1)
            - R2 U R2 L2 B2 D // no good
    - U L2 U'
        - After R2 B2 U2 L2, 1qt edges will be RD (good) and FD (good): +0+3+2(+1)
            - R2 B2 U2 L2 U F2 U2 B2 U // no good
    - U R2 U
        - After R2, 1qt edges will be RV (bad) and FH (good): +0+0+3(+3)
            - R2 U' R2 F2 R2 B2 D' // no good

Skeleton #2 based on corner solution U' R2 U' R2 U R2 U' R2 U2. L=9, 5 spare moves. RV corners on normal, HH corners on inverse.

- U' L2 U
    - After R2 F2 U2 L2, 1qt edges will be RD (bad) and FV (good), fr=1: +0+3+0(+2)
        - R2 F2 U2 L2 U F2 U' // no good
- **U' B2 R2 D**
    - After R2, 1qt edges will be RD (bad) and FV (good): +1+0+0(+3)
        - **R2 U' B2 U' L2 U2 R2 F2 U2 B2 // 14**
- **U' B2 L2 U'**
    - After L2 U2 L2, 1qt edges will be RV (good) and FH (good), fr=1: +1+2+1(+1)
        - **L2 U2 L2 U R2 F2 D L2 U2 R2 // 14**
- **U' F2 L2 U**
    - After F2 L2 F2 B2, 1qt edges will be RV (good) and FH (good): +1+3+0(+0)
        - **F2 L2 F2 B2 U L2 U' R2 U2 // 13**
- **U' B2 L2 U**
    - After L2, 1qt edges will be RV (good) and FH (good): +1+0+4(+0)
        - **L2 U' B2 U2 B2 R2 F2 D L2 U2 // 14**
- **U' (U2 R2 U)**
    - After (L2), 1qt edges will be RD (good) and FD (good): +0+0+1(+1)
        - **(L2 U' L2 B2 U' R2 F2 R2 L2) // 13**
    - After (L2), 1qt edges will be RD (good) and FD (good): +0+0+3(+1)
        - **(L2 U' F2 B2 L2 F2 U' L2 F2) // 13**
- **U' (U2 L2 D')**
    - After (F2 R2 B2 U2 B2), 1qt edges will be RD (good) and FD (good): +0+4+0(+1)
        - **(F2 R2 B2 U2 B2 U L2 U' L2 B2) // 14**
- **U' (R2 U2 L2 D')**
    - After (F2 R2), 1qt edges will be RD (good) and FD (good): +1+1+2(+1)
        - **(F2 R2 U' L2 U2 L2 U L2 B2) // 14**
- 23 more near-miss HTRs
    - (U2 B2 L2 D' B2 D)
        - After (F2 L2), 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - (F2 L2 U F2 B2 R2 D) // no good
    - (U2 B2 R2 U' F2 U)
        - After (B2 L2), 1qt edges will be RD (bad) and FH (good): +1+1+0(+3)
            - (B2 L2 U B2 U) // no good
    - (U2 L2 D B2 L2 U)
        - After (F2), 1qt edges will be RV (bad) and FH (good): +1+0+1(+3)
            - (F2 U' R2 B2 D') // no good
    - (U2 L2 D L2 D')
        - After (F2 R2 F2 L2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 R2 F2 L2 U' F2 U') // no good
    - (U2 R2 U F2 R2 D)
        - After (B2 L2), 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - (B2 L2 U R2 F2 B2 D) // no good
    - (U2 R2 U L2 U')
        - After (L2 B2), 1qt edges will be RH (good) and FH (good): +0+1+3(+0)
            - (L2 B2 U' L2 B2 R2 L2 D') // no good
    - U' (L2 U2 R2 U')
        - After (R2), 1qt edges will be RD (good) and FD (good): +1+0+3(+1)
            - (R2 U R2 F2 U2 L2 D') // no good
    - U' (L2 U2 R2 U)
        - After (L2 U2 R2), 1qt edges will be RD (good) and FD (good): +1+2+1(+1)
            - (L2 U2 R2 U R2 F2 D) // no good
    - U' (R2 U2 L2 D')
        - After (F2 R2), 1qt edges will be RD (good) and FD (good), fr=1: +1+1+0(+3)
            - (F2 R2 U L2 U) // no good
    - U' (R2 U2 L2 D)
        - After (R2 U2 B2 L2), 1qt edges will be RD (good) and FD (good): +1+3+0(+1)
            - (R2 U2 B2 L2 U' L2 U) // no good
    - U' (R2 U2 R2 U')
        - After (L2), 1qt edges will be RD (good) and FV (bad), fr=1: +1+0+1(+3)
            - (L2 U' R2 F2 D) // no good
    - U' (U2 B2 R2 U')
        - After (R2 B2), 1qt edges will be RH (bad) and FH (good): +1+1+0(+3)
            - (R2 B2 U' R2 U) // no good
    - U' (U2 F2 L2 D)
        - After (R2 F2 L2 U2 L2), 1qt edges will be RD (good) and FH (good): +1+4+0(+0)
            - (R2 F2 L2 U2 L2 U' L2 U') // no good
    - U' (U2 L2 D')
        - After (B2 L2 F2 U2 F2), 1qt edges will be RD (good) and FD (good): +0+4+0(+1)
            - (B2 L2 F2 U2 F2 U F2 U) // no good
    - U' (U2 L2 D)
        - After (L2 U2 B2 L2 F2), 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - (L2 U2 B2 L2 F2 U' R2 U') // no good
    - U' (U2 R2 U)
        - After (B2 R2), 1qt edges will be RD (good) and FV (bad): +0+1+1(+3)
            - (B2 R2 U L2 F2 D) // no good
    - U' B2 L2 U
        - After L2, 1qt edges will be RV (good) and FH (good): +1+0+4(+0)
            - L2 U' F2 U2 B2 L2 F2 U // no good
    - U' B2 L2 U'
        - After L2 U2 L2, 1qt edges will be RV (good) and FH (good), fr=1: +1+2+1(+1)
            - L2 U2 L2 U L2 B2 U' // no good
    - U' B2 R2 D
        - After R2, 1qt edges will be RD (bad) and FV (good), fr=1: +1+0+2(+2)
            - R2 U F2 U2 B2 U' // no good
    - U' B2 R2 D'
        - After L2 U2 L2, 1qt edges will be RD (bad) and FV (good), fr=1: +1+2+0(+2)
            - L2 U2 L2 U F2 U' // no good
    - U' F2 L2 U
        - After R2 U2 R2 L2, 1qt edges will be RV (good) and FV (good): +1+3+0(+1)
            - R2 U2 R2 L2 U R2 U // no good
    - U' F2 L2 U'
        - After L2 U2 L2, 1qt edges will be RV (good) and FV (good), fr=1: +1+2+0(+2)
            - L2 U2 L2 U L2 U' // no good
    - U' F2 R2 U
        - After F2, 1qt edges will be RD (bad) and FH (good): +1+0+1(+3)
            - F2 U' L2 F2 U // no good

Skeleton #3 based on corner solution L2 D' R2 U' F2 U B2 D' L2. L=9, 5 spare moves. RD corners on normal, RD corners on inverse.

- L2 D' R2 U'
    - After F2, 1qt edges will be RD (good) and FH (good): +0+0+5(+0)
        - F2 U' F2 L2 F2 L2 U2 L2 U' // no good
- **R2 U' F2 R2 U**
    - After F2, 1qt edges will be RD (good) and FH (good), fr=1: +1+0+1(+3)
        - **F2 U' R2 B2 D R2 U2 L2 D2 // 14**
    - After F2, 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
        - **F2 U F2 U2 R2 B2 D R2 // 13**
    - After F2, 1qt edges will be RD (good) and FH (good): +1+0+4(+0)
        - **F2 U' R2 U2 F2 U2 B2 D R2 // 14**
- **(L2 D R2 D')**
    - After (R2), 1qt edges will be RD (good) and FH (good): +0+0+5(+0)
        - **(R2 U F2 R2 U2 R2 U2 L2 D' L2) // 14**
        - **(R2 U F2 L2 U2 L2 U2 R2 D' L2) // 14**
        - **(R2 U' R2 U2 F2 L2 U2 L2 D R2) // 14**
        - **(R2 U' L2 U2 F2 R2 U2 R2 D R2) // 14**
- 18 more near-miss HTRs
    - (B2 R2 U' F2 U)
        - After (R2), 1qt edges will be RD (good) and FD (good): +1+0+3(+1)
            - (R2 U R2 B2 U2 R2 D') // no good
    - (F2 R2 U' B2 U)
        - After (L2), 1qt edges will be RD (good) and FD (good): +1+0+3(+1)
            - (L2 U R2 B2 U2 R2 U') // no good
    - (L2 D F2 R2 U)
        - After (L2), 1qt edges will be RD (good) and FH (good), fr=1: +1+0+1(+3)
            - (L2 U' R2 B2 U') // no good
    - (L2 D L2 D')
        - After (L2 U2 B2 U2 B2), 1qt edges will be RD (good) and FD (good): +0+4+0(+1)
            - (L2 U2 B2 U2 B2 U F2 U) // no good
    - (L2 D L2 D)
        - After (F2 U2 R2 F2), 1qt edges will be RD (good) and FD (good): +0+3+0(+1)
            - (F2 U2 R2 F2 U B2 U) // no good
    - (L2 D R2 D')
        - After (R2), 1qt edges will be RD (good) and FH (good), fr=1: +0+0+2(+3)
            - (R2 U F2 R2 L2 D') // no good
    - (L2 D R2 D)
        - After (L2 U2 L2), 1qt edges will be RD (good) and FH (good): +0+2+3(+0)
            - (L2 U2 L2 U R2 L2 U2 B2 D') // no good
    - (R2 U L2 U')
        - After (R2 B2), 1qt edges will be RD (good) and FD (good): +0+1+3(+1)
            - (R2 B2 U L2 F2 U2 L2 U') // no good
    - (R2 U L2 U)
        - After (B2 U2 R2 B2), 1qt edges will be RD (good) and FD (good): +0+3+1(+1)
            - (B2 U2 R2 B2 U L2 F2 U) // no good
    - (R2 U R2 U')
        - After (B2 R2), 1qt edges will be RD (good) and FD (good): +0+1+3(+1)
            - (B2 R2 U R2 F2 U2 L2 U') // no good
    - (R2 U R2 U)
        - After (L2 U2 B2 R2), 1qt edges will be RD (good) and FD (good): +0+3+1(+1)
            - (L2 U2 B2 R2 U R2 F2 U) // no good
    - L2 D' R2 U
        - After R2 L2 U2 B2, 1qt edges will be RD (good) and FH (good): +0+3+2(+0)
            - R2 L2 U2 B2 U' F2 U2 F2 U' // no good
    - R2 U' B2 L2 U'
        - After L2 U2 R2, 1qt edges will be RD (good) and FD (good): +1+2+1(+1)
            - L2 U2 R2 U F2 R2 D' // no good
    - R2 U' F2 L2 U'
        - After F2 L2 U2 F2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - F2 L2 U2 F2 U' F2 U // no good
    - R2 U' F2 R2 U
        - After F2, 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
            - F2 U F2 U2 L2 F2 U' // no good
    - R2 U' F2 R2 U'
        - After L2 F2 U2 R2, 1qt edges will be RD (good) and FH (good): +1+3+1(+0)
            - L2 F2 U2 R2 U' R2 F2 U // no good
    - R2 U' L2 U
        - After F2 U2 L2 B2, 1qt edges will be RD (good) and FD (good): +0+3+0(+1)
            - F2 U2 L2 B2 U F2 U // no good
    - R2 U' L2 U'
        - After L2 B2, 1qt edges will be RD (good) and FD (good): +0+1+2(+1)
            - L2 B2 U F2 U2 B2 U' // no good

Skeleton #4 based on corner solution R2 U L2 U B2 U' B2 U R2 U2. L=10, 4 spare moves. RV corners on normal, RD corners on inverse.

- R2 U L2 U
    - After L2 F2, 1qt edges will be RD (bad) and FV (good), fr=1: +0+1+0(+2)
        - L2 F2 U F2 U // no good
- **(U2 F2 L2 D F2 D')**
    - After (B2 L2), 1qt edges will be RD (good) and FH (good): +1+1+2(+0)
        - **(B2 L2 U L2 U2 L2 U R2) // 14**
- 11 more near-miss HTRs
    - (L2 U2 R2 U R2 U)
        - After (L2 B2), 1qt edges will be RD (good) and FD (good): +1+1+1(+1)
            - (L2 B2 U R2 F2 U') // no good
    - (R2 U2 L2 D L2 D)
        - After (L2 F2), 1qt edges will be RD (good) and FD (good): +1+1+0(+1)
            - (L2 F2 U B2 U') // no good
    - (R2 U2 L2 D R2 U)
        - After (L2 B2), 1qt edges will be RD (good) and FD (good): +1+1+1(+1)
            - (L2 B2 U B2 R2 D') // no good
    - (U2 F2 L2 D F2 D')
        - After (B2 L2), 1qt edges will be RD (good) and FH (good): +1+1+2(+0)
            - (B2 L2 U R2 U2 L2 U') // no good
    - F2 L2 D' B2 D'
        - After F2, 1qt edges will be RH (bad) and FV (good), fr=1: +1+0+0(+2)
            - F2 U B2 U // no good
    - F2 L2 D' F2 U'
        - After F2, 1qt edges will be RH (bad) and FH (good), fr=1: +1+0+0(+2)
            - F2 U R2 U' // no good
    - F2 R2 U' B2 D
        - After B2 U2 F2, 1qt edges will be RV (good) and FH (good): +1+2+0(+0)
            - B2 U2 F2 U' F2 U' // no good
    - F2 R2 U' B2 D'
        - After B2, 1qt edges will be RV (good) and FH (good): +1+0+2(+0)
            - B2 U' F2 U2 F2 U // no good
    - F2 R2 U' F2 U'
        - After B2, 1qt edges will be RV (good) and FD (bad), fr=1: +1+0+0(+2)
            - B2 U L2 U // no good
    - R2 U B2 R2 U'
        - After B2, 1qt edges will be RD (bad) and FH (good), fr=1: +1+0+1(+2)
            - B2 U R2 F2 D // no good
    - R2 U F2 L2 U
        - After L2 U2 L2, 1qt edges will be RV (good) and FH (good): +1+2+1(+0)
            - L2 U2 L2 U' R2 B2 D // no good

Skeleton #5 based on corner solution U L2 U2 B2 U F2 U R2 U F2 U2 R2. L=12, 2 spare moves. DD corners on normal, HH corners on inverse.

- U R2 U2 B2 D
    - After B2, 1qt edges will be FD (good) and RV (good): +0+0+0(+0)
        - B2 U R2 U' // no good
- **U B2 U2 R2 U**
    - After F2, 1qt edges will be FV (good) and RD (good): +0+0+1(+0)
        - **F2 U' R2 B2 D' F2 U2 F2 L2 // 14**
- **U' R2 U2 B2 U'**
    - After F2, 1qt edges will be FV (good) and RD (good): +0+0+1(+0)
        - **F2 U' R2 B2 D' F2 U2 F2 L2 // 14**
- **U' L2 B2 U2 B2 U**
    - After L2, 1qt edges will be FD (good) and RV (good): +1+0+0(+0)
        - **L2 U' L2 U' L2 D2 L2 B2 // 14**
- **U' B2 U2 B2 R2 U**
    - After F2, 1qt edges will be FV (good) and RD (good): +1+0+1(+0)
        - **F2 U' R2 B2 D B2 D2 L2 // 14**
- **U' (L2 U2 F2 D')**
    - After (F2 L2), 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
        - **(F2 L2 U B2 U' L2 F2 D2 B2) // 14**
- **U' (B2 L2 U2 R2 U)**
    - After (R2), 1qt edges will be FV (good) and RD (good): +1+0+0(+0)
        - **(R2 U R2 U' F2 D2 B2 L2) // 14**
- **U' (L2 F2 U2 F2 D)**
    - After (B2 R2), 1qt edges will be FV (good) and RD (good): +1+1+0(+0)
        - **(B2 R2 U F2 U B2 U2 R2) // 14**
- 29 more near-miss HTRs
    - (B2 U2 B2 R2 U B2 U')
        - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - (L2 U R2 U2 B2 D) // no good
    - (B2 U2 R2 U' L2 U)
        - After (L2), 1qt edges will be RH (good) and FH (good): +0+0+1(+0)
            - (L2 U R2 F2 U2 B2 D') // no good
    - (F2 U2 R2 U' F2 U)
        - After (F2 R2), 1qt edges will be RH (good) and FH (good): +0+1+0(+0)
            - (F2 R2 U B2 U2 L2 U) // no good
    - (L2 U2 R2 B2 U B2 U)
        - After (R2), 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - (R2 U B2 U2 L2 D) // no good
    - (R2 U2 R2 B2 U L2 U)
        - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - (L2 U R2 U2 B2 D) // no good
    - U B2 U2 L2 U'
        - After L2 U2 L2, 1qt edges will be FD (good) and RV (good): +0+2+0(+0)
            - L2 U2 L2 U L2 U' // no good
    - U B2 U2 R2 U
        - After F2, 1qt edges will be FV (good) and RD (good): +0+0+1(+0)
            - F2 U' L2 F2 U // no good
    - U F2 U2 B2 R2 D'
        - After R2, 1qt edges will be FV (good) and RD (good): +1+0+0(+0)
            - R2 U F2 U // no good
    - U R2 B2 U2 B2 D'
        - After F2, 1qt edges will be FD (good) and RV (good): +1+0+0(+0)
            - F2 U L2 U' // no good
    - U R2 U2 B2 D'
        - After F2 U2 F2, 1qt edges will be FD (good) and RV (good): +0+2+0(+0)
            - F2 U2 F2 U' L2 U' // no good
    - U' (B2 U2 R2 U')
        - After (L2), 1qt edges will be FV (good) and RD (good): +0+0+2(+0)
            - (L2 U' R2 U2 L2 U) // no good
    - U' (B2 U2 R2 U)
        - After (R2 U2 L2), 1qt edges will be FV (good) and RD (good): +0+2+0(+0)
            - (R2 U2 L2 U' R2 U') // no good
    - U' (F2 U2 F2 R2 U)
        - After (L2), 1qt edges will be FV (good) and RD (good): +1+0+1(+0)
            - (L2 U' F2 R2 D') // no good
    - U' (L2 U2 F2 D')
        - After (R2 F2 B2), 1qt edges will be FD (good) and RV (good): +0+2+0(+0)
            - (R2 F2 B2 U' L2 U) // no good
    - U' (L2 U2 R2 F2 U)
        - After (R2), 1qt edges will be FV (good) and RD (good): +1+0+1(+0)
            - (R2 U F2 L2 D') // no good
    - U' (R2 F2 U2 B2 U)
        - After (L2 B2), 1qt edges will be FV (good) and RD (good): +1+1+0(+0)
            - (L2 B2 U L2 U) // no good
    - U' (R2 U2 B2 U')
        - After (R2 F2), 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
            - (R2 F2 U R2 U') // no good
    - U' (R2 U2 F2 U')
        - After (L2), 1qt edges will be FV (good) and RD (good): +0+0+1(+0)
            - (L2 U' F2 R2 D) // no good
    - U' (R2 U2 R2 B2 U)
        - After (L2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (L2 U L2 U) // no good
    - U' (U2 F2 U2 R2 U)
        - After (L2), 1qt edges will be FV (good) and RD (good): +1+0+1(+0)
            - (L2 U' F2 R2 D) // no good
    - U' (U2 R2 U2 B2 U)
        - After (L2), 1qt edges will be FV (good) and RD (good): +1+0+0(+0)
            - (L2 U L2 U') // no good
    - U' B2 U2 B2 R2 U
        - After F2, 1qt edges will be FV (good) and RD (good): +1+0+1(+0)
            - F2 U' L2 F2 U' // no good
    - U' B2 U2 R2 D
        - After B2 U2 B2, 1qt edges will be FD (good) and RV (good): +0+2+0(+0)
            - B2 U2 B2 U' R2 U' // no good
    - U' B2 U2 R2 D'
        - After F2, 1qt edges will be FD (good) and RV (good): +0+0+0(+0)
            - F2 U L2 U' // no good
    - U' F2 U2 F2 R2 D
        - After B2, 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - B2 U' L2 U' // no good
    - U' L2 U2 B2 U
        - After L2 U2 L2, 1qt edges will be FD (good) and RV (good): +0+2+0(+0)
            - L2 U2 L2 U L2 U' // no good
    - U' L2 U2 R2 B2 U
        - After F2, 1qt edges will be FV (good) and RD (good): +1+0+1(+0)
            - F2 U R2 F2 U' // no good
    - U' L2 U2 R2 F2 D
        - After F2, 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - F2 U L2 U' // no good
    - U' R2 U2 B2 U'
        - After F2, 1qt edges will be FV (good) and RD (good): +0+0+1(+0)
            - F2 U' L2 F2 U // no good

Skeleton #6 based on corner solution F2 U' R2 D' L2 U B2 U2 R2 D' L2. L=11, 3 spare moves. RD corners on normal, FD corners on inverse.

- B2 U' R2 F2 U
    - After R2, 1qt edges will be RD (good) and FD (good): +1+0+1(+1)
        - R2 U' B2 U2 F2 R2 D' // no good
- On inverse: no variants with lower bound small enough.
- 3 more near-miss HTRs
    - F2 U' B2 L2 U
        - After R2 F2, 1qt edges will be RD (good) and FD (good): +1+1+0(+1)
            - R2 F2 U F2 U2 L2 D' // no good
    - F2 U' F2 R2 U
        - After B2 R2, 1qt edges will be RD (good) and FD (good): +1+1+0(+1)
            - B2 R2 U L2 U2 B2 U' // no good
    - L2 F2 U F2 U
        - After F2, 1qt edges will be RD (good) and FD (good): +1+0+1(+1)
            - F2 U' F2 U2 F2 L2 U' // no good

Skeleton #7 based on corner solution B2 U L2 U L2 U L2 U2 B2 U' R2 F2 U2. L=12, 2 spare moves. RV corners on normal, FD corners on inverse.

- F2 U B2 U
    - After F2, 1qt edges will be RV (good) and FV (good): +0+0+1(+1)
        - F2 U' B2 U2 B2 R2 D' // no good
- 3 more near-miss HTRs
    - (U2 B2 R2 U R2 U2 F2 U')
        - After (B2), 1qt edges will be FD (good) and RH (good): +1+0+0(+0)
            - (B2 U L2 U) // no good
    - (U2 B2 R2 U' F2 U2 R2 U)
        - After (B2), 1qt edges will be FD (good) and RH (good): +1+0+0(+0)
            - (B2 U L2 U) // no good
    - (U2 L2 D' L2 B2 U2 F2 U')
        - After (B2), 1qt edges will be FD (good) and RH (good): +1+0+1(+0)
            - (B2 U B2 L2 U) // no good

Skeleton #8 based on corner solution U L2 U B2 U' B2 U R2 U D'. L=10, 4 spare moves. HH corners on normal.

- (D) D B2 U B2 D'
    - After L2 F2 R2 F2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
        - L2 F2 R2 F2 U' L2 U' // no good
- 3 more near-miss HTRs
    - (D) D B2 U R2 F2 U
        - After B2, 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - B2 U' R2 F2 B2 D' // no good
    - U R2 U B2 L2 U L2 U'
        - After F2, 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - F2 U R2 L2 D' // no good
    - U R2 U F2 L2 U R2 U'
        - After B2, 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - B2 U R2 L2 D' // no good

Hard to find solutions:

Skeleton #9 based on corner solution R2 U L2 U2 F2 U R2 U B2 U' R2 U2 F2. L=13, 1 spare move. DD corners on normal.

- **R2 U F2 U2 R2 D**
    - After B2, 1qt edges will be FV (good) and RV (good): +0+0+0(+1)
        - **B2 U' L2 U R2 F2 U2 B2 // 14**
- **R2 U' R2 U2 F2 D'**
    - After F2, 1qt edges will be FV (good) and RV (good): +0+0+0(+1)
        - **F2 U' R2 U L2 B2 D2 B2 // 14**

Optimal is 13. Found 13 on skeleton #2.

### 2c4, scramble 7

`R' U' F U2 D2 R D F L2 U2 F D' L B2 R' D2 B2 R D2 L' F2 L B2 R' U' F`

2c4 6e, goal 14.

Skeleton #1 based on corner solution F2 U' L2 D R2 D' L2 U R2 F2 U2. L=10, 4 spare moves. RV corners on normal, FD corners on inverse.

- F2 U' L2 D
    - After F2 R2, 1qt edges will be RV (good) and FD (bad): +0+1+0(+3)
        - F2 R2 U L2 U' // no good
- 8 more near-miss HTRs
    - (R2 U2 L2 U' F2 D)
        - After (R2 U2 R2), 1qt edges will be FD (good) and RH (good): +1+2+0(+0)
            - (R2 U2 R2 U' L2 U') // no good
    - (U2 B2 L2 U' L2 D)
        - After (F2), 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - (F2 U R2 L2 U2 B2 D') // no good
    - (U2 F2 R2 D' L2 U)
        - After (F2 L2), 1qt edges will be FD (good) and RD (good): +1+1+1(+1)
            - (F2 L2 U B2 R2 U) // no good
    - (U2 L2 U B2 D')
        - After (R2), 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
            - (R2 U L2 F2 L2 F2 U') // no good
    - (U2 R2 D F2 U')
        - After (R2 F2 B2), 1qt edges will be FD (good) and RH (good): +0+2+2(+0)
            - (R2 F2 B2 U R2 F2 B2 D') // no good
    - (U2 R2 D R2 B2 D)
        - After (F2), 1qt edges will be FD (good) and RD (good): +1+0+2(+1)
            - (F2 U' B2 R2 L2 D) // no good
    - B2 D' F2 L2 D'
        - After B2, 1qt edges will be RV (good) and FD (bad): +1+0+0(+3)
            - B2 U F2 U' // no good
    - B2 D' R2 U
        - After R2, 1qt edges will be RV (good) and FH (good): +0+0+3(+0)
            - R2 U' L2 B2 R2 L2 U' // no good

Skeleton #2 based on corner solution F2 U R2 U' L2 U F2 U F2 U2 R2. L=11, 3 spare moves. DD corners on normal, FD corners on inverse.

- F2 U R2 U'
    - After L2, 1qt edges will be FD (good) and RV (good): +0+0+3(+0)
        - L2 U F2 B2 R2 F2 D' // no good
- 12 more near-miss HTRs
    - (F2 R2 U2 R2 U F2 U)
        - After (F2 R2), 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
            - (F2 R2 U F2 R2 U) // no good
    - (F2 U2 L2 D' B2 U)
        - After (B2), 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
            - (B2 U B2 R2 U2 B2 U') // no good
    - (R2 U2 B2 D' L2 U')
        - After (L2), 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
            - (L2 U L2 F2 R2 L2 D) // no good
    - (R2 U2 F2 U' B2 L2 D)
        - After (F2 R2), 1qt edges will be FD (good) and RH (good): +1+1+0(+0)
            - (F2 R2 U L2 U) // no good
    - (R2 U2 F2 U' R2 U')
        - After (R2 F2), 1qt edges will be FD (good) and RH (good): +0+1+1(+0)
            - (R2 F2 U' L2 B2 D) // no good
    - (R2 U2 L2 B2 D B2 U)
        - After (R2 F2), 1qt edges will be FD (good) and RD (good): +1+1+0(+1)
            - (R2 F2 U R2 U') // no good
    - (U2 F2 U2 R2 U R2 U')
        - After (R2 F2), 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
            - (R2 F2 U' L2 B2 D) // no good
    - B2 D L2 U'
        - After B2, 1qt edges will be FD (good) and RV (good): +0+0+3(+0)
            - B2 U' R2 F2 U2 L2 U' // no good
    - F2 U F2 L2 U
        - After F2 R2, 1qt edges will be FV (good) and RD (good): +1+1+1(+0)
            - F2 R2 U F2 R2 U' // no good
    - F2 U F2 R2 U
        - After R2 F2, 1qt edges will be FV (good) and RD (good): +1+1+0(+0)
            - R2 F2 U R2 U // no good
    - F2 U L2 D
        - After B2 R2 U2 F2, 1qt edges will be FD (good) and RV (good): +0+3+0(+0)
            - B2 R2 U2 F2 U L2 U // no good
    - F2 U L2 D'
        - After L2 U2 R2 L2, 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
            - L2 U2 R2 L2 U' B2 U // no good

Skeleton #3 based on corner solution F2 U2 L2 D' R2 U' F2 D L2 U' R2 F2 U2. L=12, 2 spare moves. RV corners on normal, DD corners on inverse.

- No variants with lower bound small enough.

Skeleton #4 based on corner solution F2 U B2 U2 L2 D' L2 D R2 U' R2 F2. L=11, 3 spare moves. RD corners on normal, FD corners on inverse.

- B2 D R2 U2 B2 D'
    - After F2, 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
        - F2 U' B2 U' // no good
- **F2 U R2 B2 U2 F2 U**
    - After R2, 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
        - **R2 U L2 U2 R2 U' L2 // 14**
- **(R2 U' R2 U')**
    - After (L2 U2 R2), 1qt edges will be FD (good) and RH (good): +0+2+1(+0)
        - **(L2 U2 R2 U B2 U2 F2 L2 U' B2) // 14**
- 14 more near-miss HTRs
    - (F2 L2 U R2 U')
        - After (B2), 1qt edges will be FD (good) and RD (good): +1+0+1(+1)
            - (B2 U' F2 U2 B2 R2 D') // no good
    - (F2 R2 U F2 U')
        - After (F2), 1qt edges will be FD (good) and RH (good): +1+0+1(+0)
            - (F2 U R2 F2 U2 F2 U') // no good
    - (L2 U' R2 F2 U')
        - After (F2 L2), 1qt edges will be FD (good) and RD (good): +1+1+0(+1)
            - (F2 L2 U R2 U2 B2 D') // no good
    - (R2 U' R2 U')
        - After (R2 U2 R2), 1qt edges will be FD (good) and RH (good): +0+2+1(+0)
            - (R2 U2 R2 U' R2 U2 L2 B2 D') // no good
    - (R2 U' R2 U)
        - After (R2), 1qt edges will be FD (good) and RH (good), fr=1: +0+0+0(+3)
            - (R2 U R2 U2 F2 U) // no good
    - B2 D R2 U2 R2 B2 D
        - After F2 R2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - F2 R2 U' R2 U' // no good
    - B2 D' F2 U2 L2 D
        - After F2, 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - F2 U' B2 U' // no good
    - F2 U R2 B2 U2 F2 U
        - After R2, 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - R2 U R2 U2 R2 U // no good
    - F2 U R2 U2 F2 U'
        - After L2, 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - L2 U' L2 U' // no good
    - F2 U' B2 U2 B2 L2 D'
        - After F2 R2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - F2 R2 U' B2 U' // no good
    - F2 U' B2 U2 B2 R2 U'
        - After B2 R2, 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - B2 R2 U' F2 R2 U' // no good
    - F2 U' F2 U2 F2 L2 U'
        - After B2 R2, 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - B2 R2 U' F2 L2 D' // no good
    - F2 U' F2 U2 F2 R2 U'
        - After R2 B2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - R2 B2 U' R2 U // no good
    - F2 U' F2 U2 R2 U
        - After L2, 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - L2 U' L2 U' // no good

Skeleton #5 based on corner solution F2 U' L2 D R2 D' L2 U R2 F2 U D. L=11, 3 spare moves. HH corners on normal.

- (U') B2 D' R2 D B2 U'
    - After R2, 1qt edges will be RH (good) and FV (bad): +0+0+0(+3)
        - R2 U R2 U' // no good
- Linearly: no variants with lower bound small enough.
- 1 more near-miss HTR
    - (U') B2 D' R2 D F2 U'
        - After L2 B2, 1qt edges will be RH (good) and FH (good): +0+1+1(+0)
            - L2 B2 U' F2 R2 D' // no good

Skeleton #6 based on corner solution F2 U R2 U' L2 U F2 U B2 U D B2. L=12, 2 spare moves. FD corners on normal.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution B2 D R2 D U L2 D' L2 D' R2 U B2. L=12, 2 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution B2 D' B2 D U B2 D L2 D' R2 U B2. L=12, 2 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Optimal is 14. Found 14 on skeleton #4.

### 2c4, scramble 8

`R' U' F L B L' F' R' F2 R2 D R' U2 B2 L' U2 F2 B2 L2 B2 U F' R' U' F`

2c4 4e, goal 14.

Skeleton #1 based on corner solution U R2 U F2 U' F2 U R2 F2 U2. L=9, 5 spare moves. RV corners on normal, HH corners on inverse.

- U L2 U
    - After B2 R2, 1qt edges will be RH (bad) and FV (good), fr=1: +0+1+1(+2)
        - B2 R2 U B2 R2 D // no good
- 16 more near-miss HTRs
    - (L2 U2 L2 D' F2 D')
        - After (B2 U2 F2 B2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (B2 U2 F2 B2 U' R2 U) // no good
    - (L2 U2 L2 D' F2 D)
        - After (F2 B2 U2 B2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (F2 B2 U2 B2 U L2 U) // no good
    - (L2 U2 R2 U' B2 U')
        - After (F2 R2 B2 R2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (F2 R2 B2 R2 U' B2 U') // no good
    - (R2 U2 L2 D' F2 D')
        - After (R2 B2 R2 F2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (R2 B2 R2 F2 U' R2 U) // no good
    - (R2 U2 R2 U' B2 U')
        - After (B2 L2), 1qt edges will be RD (bad) and FH (good): +1+1+0(+3)
            - (B2 L2 U' B2 U') // no good
    - (U2 B2 L2 D' L2 U')
        - After (B2 U2 B2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (B2 U2 B2 U R2 U) // no good
    - (U2 B2 L2 D' L2 U)
        - After (B2), 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - (B2 U R2 U2 R2 U') // no good
    - (U2 R2 U R2 B2 U')
        - After (B2 U2 B2), 1qt edges will be RH (good) and FH (good): +1+2+1(+0)
            - (B2 U2 B2 U F2 L2 D) // no good
    - U (L2 U2 L2 U')
        - After (R2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (R2 U' F2 R2 L2 D) // no good
    - U (R2 U2 L2 U')
        - After (R2 U2 B2 R2 F2), 1qt edges will be RD (good) and FH (good): +1+4+0(+0)
            - (R2 U2 B2 R2 F2 U' L2 U) // no good
    - U (U2 L2 U')
        - After (R2 U2 L2 B2 R2 F2), 1qt edges will be RD (good) and FH (good): +0+5+0(+0)
            - (R2 U2 L2 B2 R2 F2 U' L2 U) // no good
    - U (U2 L2 U)
        - After (R2), 1qt edges will be RH (bad) and FH (good), fr=1: +0+0+2(+3)
            - (R2 U' F2 R2 L2 D) // no good
    - U B2 L2 D
        - After R2 U2 F2 R2, 1qt edges will be RV (good) and FH (good): +1+3+0(+0)
            - R2 U2 F2 R2 U R2 U // no good
    - U B2 L2 D'
        - After F2 R2, 1qt edges will be RV (good) and FH (good), fr=1: +1+1+2(+1)
            - F2 R2 U' B2 R2 L2 D' // no good
    - U R2 U
        - After R2 F2, 1qt edges will be RD (bad) and FH (good), fr=1: +0+1+2(+2)
            - R2 F2 U R2 F2 B2 D' // no good
    - U R2 U'
        - After R2 L2 B2 U2 B2, 1qt edges will be RV (good) and FH (good): +0+4+0(+0)
            - R2 L2 B2 U2 B2 U F2 U // no good

Skeleton #2 based on corner solution U' L2 U' R2 U B2 U F2 U2 R2. L=10, 4 spare moves. DD corners on normal, HH corners on inverse.

- U' L2 U'
    - After F2 L2 B2 R2 F2, 1qt edges will be FD (good) and RV (good): +0+4+0(+0)
        - F2 L2 B2 R2 F2 U F2 U // no good
- 25 more near-miss HTRs
    - (B2 U2 L2 U' F2 D)
        - After (B2 R2), 1qt edges will be RH (good) and FH (good): +0+1+2(+0)
            - (B2 R2 U F2 R2 L2 D') // no good
    - (F2 L2 U2 L2 D F2 D')
        - After (F2 U2 B2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (F2 U2 B2 U R2 U') // no good
    - (F2 U2 B2 L2 D L2 U')
        - After (F2), 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - (F2 U R2 U') // no good
    - (F2 U2 F2 R2 U R2 D')
        - After (F2), 1qt edges will be RH (good) and FV (bad): +1+0+0(+3)
            - (F2 U B2 U') // no good
    - (F2 U2 L2 D' B2 U)
        - After (R2), 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - (R2 U' B2 L2 F2 L2 D') // no good
    - (F2 U2 L2 D' F2 D)
        - After (L2 B2 R2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (L2 B2 R2 B2 U B2 U') // no good
    - (L2 B2 U2 B2 U R2 U')
        - After (F2 R2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (F2 R2 U' F2 U') // no good
    - (L2 F2 U2 F2 D L2 D')
        - After (L2 F2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (L2 F2 U' R2 U') // no good
    - (L2 U2 B2 U' L2 U')
        - After (F2), 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - (F2 U' F2 U2 R2 F2 U) // no good
    - (L2 U2 B2 U' R2 U)
        - After (F2 R2 U2 F2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 R2 U2 F2 U F2 U') // no good
    - U' (B2 U2 F2 R2 D)
        - After (F2 B2 L2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (F2 B2 L2 U' B2 U') // no good
    - U' (B2 U2 L2 U')
        - After (R2 F2 L2 B2 R2), 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - (R2 F2 L2 B2 R2 U R2 U') // no good
    - U' (B2 U2 L2 U)
        - After (B2 L2 F2 U2 L2), 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - (B2 L2 F2 U2 L2 U' R2 U') // no good
    - U' (F2 U2 F2 L2 U)
        - After (R2 B2), 1qt edges will be RD (good) and FD (good): +1+1+1(+1)
            - (R2 B2 U F2 R2 U) // no good
    - U' (F2 U2 R2 D')
        - After (L2 F2 B2), 1qt edges will be RD (good) and FH (good): +0+2+2(+0)
            - (L2 F2 B2 U B2 R2 L2 D') // no good
    - U' (L2 B2 U2 B2 U)
        - After (F2 L2), 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - (F2 L2 U B2 R2 U') // no good
    - U' (L2 U2 B2 U')
        - After (L2), 1qt edges will be RD (good) and FD (good): +0+0+3(+1)
            - (L2 U L2 F2 U2 L2 D') // no good
    - U' (R2 B2 U2 B2 U)
        - After (L2 F2), 1qt edges will be RD (good) and FH (good): +1+1+2(+0)
            - (L2 F2 U F2 R2 L2 D') // no good
    - U' (R2 U2 B2 U)
        - After (F2 U2 R2 B2), 1qt edges will be RD (good) and FD (good): +0+3+0(+1)
            - (F2 U2 R2 B2 U' L2 U) // no good
    - U' B2 L2 U
        - After R2 B2, 1qt edges will be FV (good) and RD (good): +1+1+1(+0)
            - R2 B2 U F2 R2 U' // no good
    - U' B2 R2 D
        - After L2 F2, 1qt edges will be FD (good) and RV (good): +1+1+2(+0)
            - L2 F2 U B2 R2 L2 D' // no good
    - U' F2 L2 U
        - After R2 B2, 1qt edges will be FV (good) and RD (good): +1+1+2(+0)
            - R2 B2 U B2 R2 L2 D' // no good
    - U' F2 R2 U
        - After R2, 1qt edges will be FV (good) and RD (good): +1+0+3(+0)
            - R2 U R2 B2 U2 R2 D // no good
    - U' L2 U
        - After R2 B2 L2 U2 B2, 1qt edges will be FD (good) and RV (good): +0+4+0(+0)
            - R2 B2 L2 U2 B2 U' F2 U // no good
    - U' R2 U'
        - After L2 B2, 1qt edges will be FV (good) and RD (good): +0+1+3(+0)
            - L2 B2 U' F2 L2 F2 B2 D' // no good

Skeleton #3 based on corner solution R2 D' R2 U' L2 U R2 D' R2 B2 U2. L=10, 4 spare moves. RV corners on normal, RD corners on inverse.

- R2 D' L2 U'
    - After F2, 1qt edges will be RV (good) and FH (good), fr=1: +0+0+3(+1)
        - F2 U' F2 R2 U2 F2 U // no good
- 11 more near-miss HTRs
    - (R2 U2 L2 D F2 D)
        - After (F2 R2), 1qt edges will be RD (good) and FH (good): +1+1+2(+0)
            - (F2 R2 U' L2 U2 L2 U) // no good
    - (U2 F2 R2 U R2 D')
        - After (F2), 1qt edges will be RH (bad) and FH (good): +1+0+0(+3)
            - (F2 U B2 U) // no good
    - (U2 L2 D' F2 D)
        - After (F2 L2), 1qt edges will be RD (good) and FD (good): +0+1+0(+1)
            - (F2 L2 U B2 U) // no good
    - (U2 L2 D' L2 B2 U')
        - After (B2), 1qt edges will be RV (bad) and FD (good): +1+0+0(+3)
            - (B2 U B2 U') // no good
    - (U2 L2 D' R2 B2 U')
        - After (B2 R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (B2 R2 L2 U L2 B2 U') // no good
    - (U2 R2 U' B2 U)
        - After (B2 L2), 1qt edges will be RV (bad) and FD (good): +0+1+0(+3)
            - (B2 L2 U L2 U') // no good
    - (U2 R2 U' L2 F2 D')
        - After (F2), 1qt edges will be RD (good) and FD (good): +1+0+2(+1)
            - (F2 U F2 B2 R2 D) // no good
    - B2 R2 D B2 U
        - After F2 R2 L2, 1qt edges will be RV (good) and FH (good): +1+2+0(+0)
            - F2 R2 L2 U' L2 U' // no good
    - F2 L2 U F2 D
        - After L2, 1qt edges will be RH (bad) and FH (good): +1+0+0(+3)
            - L2 U' F2 U' // no good
    - F2 R2 D B2 U
        - After R2, 1qt edges will be RV (good) and FH (good): +1+0+3(+0)
            - R2 U' R2 B2 R2 L2 U' // no good
    - R2 D' B2 R2 D
        - After F2 B2 R2, 1qt edges will be RV (good) and FH (good): +1+2+0(+0)
            - F2 B2 R2 U' R2 U' // no good

Skeleton #4 based on corner solution R2 D R2 D B2 D' B2 D' B2 U2 L2. L=11, 3 spare moves. DD corners on normal, RD corners on inverse.

- L2 U L2 D'
    - After R2 F2 U2 R2, 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
        - R2 F2 U2 R2 U' F2 U // no good
- **(B2 U2 L2 U B2 U')**
    - After (R2), 1qt edges will be RD (good) and FH (good): +0+0+3(+0)
        - **(R2 U' L2 B2 U2 L2 U R2) // 14**
- 11 more near-miss HTRs
    - (B2 U2 L2 U B2 U')
        - After (R2), 1qt edges will be RD (good) and FH (good): +0+0+3(+0)
            - (R2 U' R2 F2 U2 R2 D') // no good
    - (F2 L2 U2 L2 D' B2 U')
        - After (B2), 1qt edges will be RD (good) and FD (good): +1+0+1(+1)
            - (B2 U F2 R2 D') // no good
    - (L2 U2 B2 U F2 L2 D')
        - After (B2), 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
            - (B2 U R2 U') // no good
    - (L2 U2 F2 D L2 D)
        - After (B2 L2 F2 B2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (B2 L2 F2 B2 U B2 U) // no good
    - (L2 U2 R2 F2 D' B2 U')
        - After (L2), 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
            - (L2 U F2 U') // no good
    - (L2 U2 R2 F2 D' F2 U')
        - After (L2 B2), 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - (L2 B2 U' L2 U) // no good
    - (R2 U2 F2 U L2 D)
        - After (F2 L2), 1qt edges will be RD (good) and FH (good): +0+1+2(+0)
            - (F2 L2 U B2 R2 L2 D) // no good
    - B2 L2 U' B2 U'
        - After L2 F2, 1qt edges will be FD (good) and RV (good): +1+1+1(+0)
            - L2 F2 U' R2 B2 U // no good
    - B2 R2 D' B2 U'
        - After R2 B2, 1qt edges will be FV (good) and RD (good): +1+1+1(+0)
            - R2 B2 U' L2 B2 D' // no good
    - F2 L2 U' F2 U'
        - After F2, 1qt edges will be FV (good) and RD (good): +1+0+1(+0)
            - F2 U L2 B2 D' // no good
    - L2 U R2 U'
        - After L2 B2 U2 L2, 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
            - L2 B2 U2 L2 U' F2 U // no good

Skeleton #5 based on corner solution U R2 U2 B2 U R2 D B2 D' R2 F2. L=10, 4 spare moves. RD corners on normal, HH corners on inverse.

- U L2 U2 F2 U
    - After R2, 1qt edges will be RD (good) and FH (good): +0+0+4(+0)
        - R2 U' F2 R2 F2 U2 B2 D' // no good
- 13 more near-miss HTRs
    - (B2 L2 U B2 U')
        - After (L2 F2), 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - (L2 F2 U' B2 L2 U2 R2 U') // no good
    - (F2 L2 U B2 U')
        - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - (L2 U L2 F2 U2 F2 D') // no good
    - (L2 U' L2 U)
        - After (R2), 1qt edges will be RV (bad) and FH (good): +0+0+1(+3)
            - (R2 U' B2 R2 U2 R2 U') // no good
    - U B2 R2 U2 L2 U'
        - After L2, 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
            - L2 U' R2 F2 R2 B2 U' // no good
    - U' (F2 L2 D')
        - After (F2 B2 U2 L2), 1qt edges will be FV (good) and RD (good): +1+3+0(+0)
            - (F2 B2 U2 L2 U' B2 U') // no good
    - U' (F2 L2 D)
        - After (R2 U2 F2 B2), 1qt edges will be FV (good) and RD (good): +1+3+0(+0)
            - (R2 U2 F2 B2 U F2 U') // no good
    - U' (L2 U')
        - After (L2), 1qt edges will be FD (good) and RV (good): +0+0+3(+0)
            - (L2 U F2 R2 F2 B2 U) // no good
    - U' (L2 U)
        - After (F2 R2 U2 F2), 1qt edges will be FD (good) and RV (good): +0+3+1(+0)
            - (F2 R2 U2 F2 U F2 R2 D') // no good
    - U' (R2 U')
        - After (B2 R2 F2 R2), 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
            - (B2 R2 F2 R2 U' L2 U') // no good
    - U' B2 U2 B2 L2 D
        - After R2 L2 F2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - R2 L2 F2 U' L2 U // no good
    - U' F2 U2 L2 U'
        - After R2, 1qt edges will be RD (good) and FH (good): +0+0+4(+0)
            - R2 U' F2 R2 F2 U2 B2 D' // no good
    - U' L2 B2 U2 B2 U
        - After R2, 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
            - R2 U' L2 F2 R2 F2 D' // no good
    - U' L2 F2 U2 F2 U
        - After F2, 1qt edges will be RD (good) and FD (good): +1+0+2(+1)
            - F2 U' L2 F2 B2 D // no good

Skeleton #6 based on corner solution F2 U' B2 D' L2 U F2 U2 R2 D' L2 U2. L=12, 2 spare moves. RV corners on normal, FD corners on inverse.

- F2 U' L2 F2 U
    - After B2, 1qt edges will be RV (good) and FH (good): +1+0+1(+0)
        - B2 U R2 U2 L2 B2 D // no good
- 15 more near-miss HTRs
    - (L2 U2 R2 U R2 U2 F2 D)
        - After (F2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (F2 U' R2 U) // no good
    - (L2 U2 R2 U' F2 U2 R2 D')
        - After (B2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (B2 U' L2 U) // no good
    - (U2 L2 D L2 U2 F2 U')
        - After (R2 B2), 1qt edges will be FD (good) and RH (good): +0+1+1(+0)
            - (R2 B2 U' F2 L2 D') // no good
    - (U2 L2 D R2 U2 B2 U')
        - After (L2 F2), 1qt edges will be FD (good) and RH (good): +0+1+1(+0)
            - (L2 F2 U' L2 B2 U) // no good
    - (U2 L2 D' B2 U2 R2 U)
        - After (L2 F2), 1qt edges will be FD (good) and RH (good): +0+1+1(+0)
            - (L2 F2 U' B2 R2 D') // no good
    - (U2 L2 D' F2 U2 L2 U)
        - After (R2 B2), 1qt edges will be FD (good) and RH (good): +0+1+1(+0)
            - (R2 B2 U' R2 F2 U) // no good
    - (U2 L2 D' R2 F2 U2 F2 U')
        - After (F2), 1qt edges will be FD (good) and RH (good): +1+0+1(+0)
            - (F2 U' F2 L2 U') // no good
    - (U2 R2 U L2 U2 F2 U')
        - After (R2), 1qt edges will be FD (good) and RD (good): +0+0+1(+1)
            - (R2 U B2 R2 U) // no good
    - (U2 R2 U R2 U2 B2 U')
        - After (B2 R2), 1qt edges will be FD (good) and RH (good): +0+1+1(+0)
            - (B2 R2 U' R2 B2 U) // no good
    - (U2 R2 U R2 U2 L2 F2 D)
        - After (F2), 1qt edges will be FD (good) and RD (good): +1+0+0(+1)
            - (F2 U' R2 U) // no good
    - (U2 R2 U' B2 U2 R2 U)
        - After (B2 R2), 1qt edges will be FD (good) and RH (good): +0+1+1(+0)
            - (B2 R2 U' R2 B2 U) // no good
    - (U2 R2 U' F2 U2 L2 U)
        - After (R2), 1qt edges will be FD (good) and RD (good): +0+0+1(+1)
            - (R2 U B2 R2 U) // no good
    - (U2 R2 U' R2 B2 U2 F2 U')
        - After (R2), 1qt edges will be FD (good) and RH (good): +1+0+1(+0)
            - (R2 U' B2 L2 D') // no good
    - L2 F2 U L2 U
        - After B2, 1qt edges will be RV (good) and FH (good): +1+0+1(+0)
            - B2 U L2 U2 L2 F2 D' // no good
    - R2 F2 U R2 U
        - After F2, 1qt edges will be RV (good) and FH (good): +1+0+1(+0)
            - F2 U R2 U2 L2 F2 U // no good

Skeleton #7 based on corner solution R2 D B2 U2 L2 U B2 U' L2 D R2 B2. L=11, 3 spare moves. RD corners on normal, RD corners on inverse.

- L2 U R2 U2 L2 F2 U'
    - After B2 R2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
        - B2 R2 U L2 U // no good
- 6 more near-miss HTRs
    - (B2 L2 U' L2 U)
        - After (F2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (F2 U R2 U2 R2 L2 F2 D) // no good
    - (B2 L2 U' R2 U)
        - After (R2), 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
            - (R2 U L2 U2 F2 D') // no good
    - (F2 L2 U' R2 U)
        - After (B2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (B2 U R2 U2 R2 L2 F2 D) // no good
    - (L2 U B2 U')
        - After (R2), 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - (R2 U R2 U2 B2 U') // no good
    - (L2 U F2 U')
        - After (F2), 1qt edges will be RV (bad) and FD (good): +0+0+0(+3)
            - (F2 U L2 U2 F2 D') // no good
    - L2 U R2 U2 R2 F2 U'
        - After F2 L2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - F2 L2 U R2 U // no good

Skeleton #8 based on corner solution U R2 U F2 U' F2 U' B2 D U F2 R2. L=11, 3 spare moves. RD corners on normal.

- U B2 R2 U' L2 D F2 D
    - After R2, 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
        - R2 U' R2 L2 D // no good

Optimal is 14. Found 14 on skeleton #4.

### 2c4, scramble 9

`R' U' F U' F' U' D2 L' B2 U' F' D2 R D2 L2 U2 L B2 R' B2 U2 B2 U' R' U' F`

2c4 6e, goal 14.

Skeleton #1 based on corner solution R2 D R2 U' B2 D B2 U B2 U2. L=10, 4 spare moves. FV corners on normal, RD corners on inverse.

- R2 D F2 L2 U
    - After F2, 1qt edges will be FV (good) and RH (good): +1+0+2(+0)
        - F2 U R2 U2 L2 U // no good
- 9 more near-miss HTRs
    - (U2 B2 D' B2 R2 U')
        - After (F2 U2 F2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (F2 U2 F2 U R2 F2 U) // no good
    - (U2 B2 D' B2 R2 U)
        - After (F2), 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
            - (F2 U R2 F2 U2 R2 U') // no good
    - (U2 F2 U' B2 R2 D)
        - After (F2 L2), 1qt edges will be RD (good) and FH (good): +1+1+2(+0)
            - (F2 L2 U' B2 U2 B2 U') // no good
    - (U2 F2 U' F2 R2 U')
        - After (F2 U2 B2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (F2 U2 B2 U F2 L2 U) // no good
    - (U2 F2 U' F2 R2 U)
        - After (B2), 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
            - (B2 U F2 L2 U2 B2 U') // no good
    - B2 R2 D' F2 U
        - After R2 F2, 1qt edges will be FV (good) and RH (good): +1+1+2(+0)
            - R2 F2 U' B2 U2 B2 U' // no good
    - L2 U B2 R2 U
        - After R2 F2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+1(+1)
            - R2 F2 U R2 F2 D // no good
    - R2 D F2 L2 U'
        - After F2 U2 F2, 1qt edges will be FV (good) and RH (good): +1+2+0(+0)
            - F2 U2 F2 U L2 U' // no good
    - R2 D F2 R2 U
        - After F2 R2, 1qt edges will be FV (good) and RV (good), fr=1: +1+1+0(+2)
            - F2 R2 U F2 U' // no good

Skeleton #2 based on corner solution R2 D' R2 U F2 D' F2 U' R2 B2 U2. L=10, 4 spare moves. RV corners on normal, RD corners on inverse.

- L2 U' L2 U
    - After R2 B2, 1qt edges will be RV (good) and FH (good): +0+1+1(+0)
        - R2 B2 U F2 R2 U' // no good
- 4 more near-miss HTRs
    - (U2 L2 D' L2 B2 D)
        - After (R2), 1qt edges will be RD (good) and FH (good): +1+0+3(+0)
            - (R2 U F2 B2 U2 L2 D') // no good
    - (U2 R2 U' B2 D')
        - After (F2), 1qt edges will be RD (good) and FD (good): +0+0+3(+1)
            - (F2 U L2 F2 R2 B2 D) // no good
    - F2 L2 U B2 D
        - After L2 U2 L2, 1qt edges will be RV (good) and FH (good), fr=1: +1+2+0(+1)
            - L2 U2 L2 U' R2 U' // no good
    - L2 U' F2 R2 D'
        - After B2 R2, 1qt edges will be RV (good) and FH (good): +1+1+2(+0)
            - B2 R2 U' L2 F2 B2 D' // no good

Skeleton #3 based on corner solution U2 L2 D L2 U' B2 U F2 D R2 B2 U2. L=11, 3 spare moves. RV corners on normal, RV corners on inverse.

- U2 R2 U R2 D'
    - After B2 L2 F2 B2, 1qt edges will be RV (good) and FH (good): +0+3+0(+0)
        - B2 L2 F2 B2 U' B2 U // no good
- 1 more near-miss HTR
    - (R2 U2 R2 U' B2 D)
        - After (R2 B2), 1qt edges will be RV (good) and FH (good), fr=1: +1+1+0(+1)
            - (R2 B2 U L2 U') // no good

Skeleton #4 based on corner solution U2 L2 D' R2 U R2 U' B2 D' B2 U2. L=11, 3 spare moves. FV corners on normal, RV corners on inverse.

- U2 L2 D' L2 U
    - After R2 F2, 1qt edges will be FD (bad) and RV (good), fr=1: +0+1+0(+2)
        - R2 F2 U R2 U' // no good
- 6 more near-miss HTRs
    - (B2 U2 F2 U' R2 D)
        - After (B2 L2), 1qt edges will be RV (good) and FV (good): +1+1+0(+1)
            - (B2 L2 U R2 U') // no good
    - (U2 B2 D F2 L2 D')
        - After (B2), 1qt edges will be RV (good) and FD (bad), fr=1: +1+0+0(+2)
            - (B2 U F2 U') // no good
    - (U2 F2 U F2 R2 U')
        - After (B2), 1qt edges will be RV (good) and FH (good), fr=1: +1+0+1(+1)
            - (B2 U F2 R2 D') // no good
    - U2 B2 R2 U B2 D'
        - After R2 F2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - R2 F2 U' B2 U // no good
    - U2 F2 L2 D F2 U'
        - After L2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+1(+1)
            - L2 U B2 R2 D // no good
    - U2 L2 D' F2 L2 U'
        - After L2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+1(+1)
            - L2 U B2 R2 D' // no good

Skeleton #5 based on corner solution R2 D R2 U2 F2 U' F2 U' B2 D. L=10, 4 spare moves. HH corners on normal, RD corners on inverse.

- (U') L2 U
    - After R2 F2 U2 R2 B2, 1qt edges will be FD (good) and RD (good): +0+2+0(+1)
        - R2 F2 U2 R2 B2 U' R2 U' // no good
- 19 more near-miss HTRs
    - (U' R2 F2 U')
        - After (F2 R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (F2 R2 L2 U F2 U2 F2 L2 U) // no good
    - (U' R2 F2 U)
        - After (F2 U2 B2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (F2 U2 B2 U' F2 R2 U2 L2 U') // no good
    - (U') B2 R2 D
        - After R2 U2 B2, 1qt edges will be FV (bad) and RD (good), fr=1: +1+0+0(+3)
            - R2 U2 B2 U' F2 U // no good
    - (U') B2 R2 D'
        - After F2 U2 L2, 1qt edges will be FV (bad) and RD (good), fr=1: +1+0+0(+3)
            - F2 U2 L2 U B2 U // no good
    - (U') R2 U
        - After F2 R2 U2 B2 R2, 1qt edges will be FD (good) and RD (good): +0+2+1(+1)
            - F2 R2 U2 B2 R2 U' F2 R2 U' // no good
    - L2 U B2 U2 R2 D'
        - After R2 B2, 1qt edges will be RH (good) and FH (good): +0+1+2(+0)
            - R2 B2 U' L2 F2 B2 D // no good
    - L2 U F2 U2 B2 R2 U
        - After F2 L2, 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - F2 L2 U B2 R2 U' // no good
    - L2 U' R2 U2 B2 D
        - After L2 F2, 1qt edges will be RH (good) and FH (good): +0+1+2(+0)
            - L2 F2 U' R2 F2 B2 D // no good
    - L2 U' R2 U2 L2 F2 U'
        - After F2 L2, 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - F2 L2 U B2 R2 U // no good
    - R2 D B2 U2 L2 D'
        - After B2 L2 F2 R2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - B2 L2 F2 R2 U' R2 U' // no good
    - R2 D B2 U2 R2 D'
        - After L2 B2 R2 F2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - L2 B2 R2 F2 U' L2 U' // no good
    - R2 D F2 U2 L2 U'
        - After F2 R2 B2 L2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - F2 R2 B2 L2 U' F2 U' // no good
    - R2 D F2 U2 R2 U'
        - After L2 B2 R2 F2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - L2 B2 R2 F2 U' B2 U' // no good
    - R2 D' L2 U2 B2 U
        - After R2 F2 L2 B2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - R2 F2 L2 B2 U' F2 U' // no good
    - R2 D' L2 U2 F2 D
        - After L2 B2 R2 F2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - L2 B2 R2 F2 U' L2 U' // no good
    - R2 D' L2 U2 L2 B2 U'
        - After F2, 1qt edges will be RH (good) and FV (bad): +1+0+0(+3)
            - F2 U' L2 U' // no good
    - R2 D' L2 U2 R2 F2 D'
        - After B2, 1qt edges will be RH (good) and FD (bad): +1+0+0(+3)
            - B2 U' F2 U // no good
    - R2 D' R2 U2 B2 U
        - After B2 L2 F2 R2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - B2 L2 F2 R2 U' B2 U' // no good
    - R2 D' R2 U2 F2 D
        - After B2 L2 F2 R2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - B2 L2 F2 R2 U' R2 U' // no good

Skeleton #6 based on corner solution U2 L2 D L2 U2 B2 U' F2 U' F2 R2 D'. L=11, 3 spare moves. HH corners on normal, RV corners on inverse.

- (U) U2 R2 U
    - After R2 U2 B2 R2 B2 R2, 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
        - R2 U2 B2 R2 B2 R2 U R2 U' // no good
- **(U) U2 B2 R2 U'**
    - After R2 L2 F2 U2 R2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
        - **R2 L2 F2 U2 R2 U L2 U L2 // 14**
- **(U) U2 B2 R2 U**
    - After L2 U2 R2 L2 F2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
        - **L2 U2 R2 L2 F2 U' L2 U L2 // 14**
- **(U L2 U')**
    - After (L2), 1qt edges will be RV (good) and FV (good), fr=1: +0+0+1(+2)
        - **(L2 U F2 L2 U2 L2 U' R2 B2 U2 L2) // 14**
    - After (L2), 1qt edges will be RV (good) and FV (good): +0+0+2(+1)
        - **(L2 U F2 R2 L2 U2 L2 U' R2 B2 U2) // 14**
        - **(L2 U' R2 U2 F2 R2 L2 U R2 B2 U2) // 14**
- 16 more near-miss HTRs
    - (U B2 L2 U)
        - After (L2 B2), 1qt edges will be RV (good) and FH (good): +1+1+1(+0)
            - (L2 B2 U' L2 U2 L2 F2 U') // no good
    - (U L2 U')
        - After (L2), 1qt edges will be RV (good) and FV (good), fr=1: +0+0+1(+2)
            - (L2 U F2 R2 U2 L2 U') // no good
    - (U) R2 U2 R2 U'
        - After F2 U2 B2 L2, 1qt edges will be RD (good) and FD (good): +1+1+0(+1)
            - F2 U2 B2 L2 U F2 U // no good
    - (U) U2 B2 R2 U
        - After R2 U2 B2 R2 L2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - R2 U2 B2 R2 L2 U' B2 U' // no good
    - (U) U2 B2 R2 U'
        - After B2 R2 L2 U2 L2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - B2 R2 L2 U2 L2 U B2 U' // no good
    - (U) U2 F2 L2 D'
        - After L2 B2 U2 F2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - L2 B2 U2 F2 U' R2 U' // no good
    - (U) U2 F2 R2 U
        - After B2 R2 U2 R2, 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - B2 R2 U2 R2 U L2 B2 D // no good
    - (U) U2 F2 R2 U'
        - After R2 F2 U2 B2, 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - R2 F2 U2 B2 U' R2 B2 U' // no good
    - (U) U2 R2 U'
        - After F2 U2 F2 B2 L2, 1qt edges will be RD (good) and FD (good): +0+2+0(+1)
            - F2 U2 F2 B2 L2 U F2 U // no good
    - L2 U2 L2 D L2 U2 F2 U
        - After B2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - B2 U R2 F2 D // no good
    - L2 U2 L2 D' B2 U2 R2 U'
        - After F2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - F2 U L2 B2 D // no good
    - U2 L2 D L2 U2 L2 F2 U
        - After B2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - B2 U R2 F2 D // no good
    - U2 L2 D R2 U2 B2 D'
        - After B2, 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - B2 U' L2 U' // no good
    - U2 L2 D R2 U2 F2 U'
        - After B2, 1qt edges will be RH (good) and FH (good): +0+0+1(+0)
            - B2 U' R2 B2 U // no good
    - U2 L2 D' B2 U2 L2 U
        - After F2, 1qt edges will be RH (good) and FH (good): +0+0+1(+0)
            - F2 U' L2 F2 U // no good
    - U2 L2 D' F2 U2 L2 D
        - After B2, 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - B2 U' L2 U' // no good

Skeleton #7 based on corner solution R2 U F2 D' U' B2 D' R2 D' B2 D. L=11, 3 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution R2 U' L2 U' D' L2 D L2 D' F2 D. L=11, 3 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Optimal is 14. Found 14 on skeleton #6.

### 2c4, scramble 10

`R' U' F R F U F D' F' U2 R' U' R' U2 F2 D2 B2 R2 B2 U R2 F2 B2 R' U' F`

2c4 6e, goal 14.

Skeleton #1 based on corner solution F2 D' L2 U F2 D' R2 U F2 L2. L=9, 5 spare moves. FD corners on normal, FD corners on inverse.

- B2 U' R2 U
    - After F2 L2, 1qt edges will be FD (good) and RD (good): +0+1+3(+1)
        - F2 L2 U B2 R2 F2 B2 D' // no good
- 20 more near-miss HTRs
    - (B2 D B2 U')
        - After (R2 B2 R2 B2), 1qt edges will be FD (good) and RH (good): +0+3+2(+0)
            - (R2 B2 R2 B2 U' B2 R2 L2 D') // no good
    - (B2 D F2 U')
        - After (F2 R2 F2 R2), 1qt edges will be FD (good) and RH (good): +0+3+2(+0)
            - (F2 R2 F2 R2 U' R2 L2 B2 D) // no good
    - (F2 U B2 D')
        - After (F2 L2 F2 L2 B2), 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - (F2 L2 F2 L2 B2 U R2 U') // no good
    - (F2 U B2 D)
        - After (L2 F2 R2 U2 B2), 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - (L2 F2 R2 U2 B2 U' B2 U') // no good
    - (F2 U L2 B2 D)
        - After (R2 F2), 1qt edges will be FH (bad) and RH (good): +1+1+0(+3)
            - (R2 F2 U L2 U) // no good
    - (F2 U L2 F2 U)
        - After (B2), 1qt edges will be FD (good) and RH (good): +1+0+1(+0)
            - (B2 U' R2 B2 U') // no good
    - (F2 U R2 F2 U)
        - After (R2 F2), 1qt edges will be FD (good) and RD (good): +1+1+0(+1)
            - (R2 F2 U R2 U) // no good
    - (L2 B2 D' L2 U)
        - After (R2 F2), 1qt edges will be FD (good) and RD (good): +1+1+0(+1)
            - (R2 F2 U R2 U) // no good
    - (L2 B2 D' R2 U)
        - After (F2 R2), 1qt edges will be FD (good) and RD (good): +1+1+1(+1)
            - (F2 R2 U F2 R2 U) // no good
    - (L2 F2 U' L2 U)
        - After (B2), 1qt edges will be FD (good) and RH (good): +1+0+4(+0)
            - (B2 U R2 B2 R2 U2 L2 D') // no good
    - (R2 F2 U' L2 D)
        - After (B2 R2 L2), 1qt edges will be FD (good) and RD (good): +1+2+0(+1)
            - (B2 R2 L2 U' F2 U) // no good
    - B2 U' F2 L2 U
        - After F2 B2 U2 R2, 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - F2 B2 U2 R2 U R2 B2 D // no good
    - B2 U' F2 L2 U'
        - After L2, 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - L2 U R2 F2 R2 L2 D // no good
    - F2 D' B2 L2 D'
        - After F2 L2 B2 R2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - F2 L2 B2 R2 U' F2 U // no good
    - F2 D' B2 R2 U'
        - After B2 L2 F2 R2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - B2 L2 F2 R2 U' L2 U // no good
    - F2 D' F2 L2 D'
        - After B2 R2 F2 L2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - B2 R2 F2 L2 U' B2 U // no good
    - F2 D' F2 R2 U'
        - After F2 R2 B2 L2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - F2 R2 B2 L2 U' R2 U // no good
    - L2 B2 U B2 U
        - After F2 B2 U2 L2, 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - F2 B2 U2 L2 U R2 B2 U // no good
    - L2 B2 U B2 U'
        - After L2 U2 F2 B2, 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - L2 U2 F2 B2 U' R2 B2 U // no good
    - R2 B2 U F2 U'
        - After L2, 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - L2 U R2 B2 R2 L2 U // no good

Skeleton #2 based on corner solution L2 U2 B2 D' F2 U F2 U' R2 D F2. L=11, 3 spare moves. FD corners on normal, DD corners on inverse.

- F2 U2 R2 D' R2 U
    - After F2 U2 B2, 1qt edges will be FD (good) and RH (good): +0+2+0(+0)
        - F2 U2 B2 U' R2 U' // no good
- 6 more near-miss HTRs
    - (F2 U' B2 D')
        - After (R2 U2 B2 L2), 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
            - (R2 U2 B2 L2 U' L2 U') // no good
    - (F2 U' B2 D)
        - After (F2 R2), 1qt edges will be FV (good) and RD (good): +0+1+2(+0)
            - (F2 R2 U F2 B2 R2 D') // no good
    - (F2 U' F2 U)
        - After (F2 R2), 1qt edges will be FD (good) and RV (good): +0+1+1(+0)
            - (F2 R2 U F2 R2 U') // no good
    - (F2 U' L2 B2 D')
        - After (R2 F2), 1qt edges will be FD (good) and RV (good): +1+1+0(+0)
            - (R2 F2 U' B2 U') // no good
    - F2 L2 U2 L2 U R2 U'
        - After F2 R2, 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
            - F2 R2 U' R2 F2 U' // no good
    - L2 U2 B2 D' L2 B2 U'
        - After R2 F2, 1qt edges will be FD (good) and RD (good): +1+1+0(+1)
            - R2 F2 U' F2 U // no good

Skeleton #3 based on corner solution B2 U L2 U' B2 U L2 U' F2 R2 U2. L=10, 4 spare moves. FV corners on normal, FD corners on inverse.

- B2 U R2 D'
    - After B2 U2 R2 B2 R2, 1qt edges will be FV (good) and RH (good): +0+4+0(+0)
        - B2 U2 R2 B2 R2 U B2 U // no good
- 9 more near-miss HTRs
    - (U2 B2 U' L2 B2 D')
        - After (L2), 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - (L2 U L2 U2 R2 L2 U) // no good
    - (U2 F2 D' B2 U)
        - After (F2 L2 B2 L2), 1qt edges will be FD (good) and RD (good): +0+3+0(+1)
            - (F2 L2 B2 L2 U R2 U') // no good
    - (U2 F2 D' F2 U)
        - After (R2), 1qt edges will be FD (good) and RD (good): +0+0+3(+1)
            - (R2 U' L2 F2 R2 F2 D') // no good
    - (U2 F2 D' R2 F2 U')
        - After (R2 F2), 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
            - (R2 F2 U' B2 R2 U') // no good
    - (U2 L2 B2 U L2 U')
        - After (R2 L2 B2), 1qt edges will be FD (good) and RH (good): +1+2+1(+0)
            - (R2 L2 B2 U F2 R2 U) // no good
    - (U2 R2 B2 U L2 D')
        - After (L2 F2), 1qt edges will be FD (good) and RH (good): +1+1+2(+0)
            - (L2 F2 U' F2 R2 L2 D) // no good
    - (U2 R2 F2 D L2 U')
        - After (F2 B2 R2), 1qt edges will be FD (good) and RD (good): +1+2+0(+1)
            - (F2 B2 R2 U L2 U') // no good
    - F2 D L2 U
        - After B2 U2 F2, 1qt edges will be FV (good) and RH (good), fr=1: +0+2+0(+1)
            - B2 U2 F2 U' L2 U // no good
    - F2 D L2 U'
        - After F2, 1qt edges will be FV (good) and RH (good): +0+0+4(+0)
            - F2 U R2 U2 B2 L2 B2 U' // no good

Skeleton #4 based on corner solution L2 U2 B2 D F2 U' F2 U L2 D' F2 U2. L=12, 2 spare moves. FV corners on normal, DD corners on inverse.

- L2 U2 B2 D B2 U'
    - After F2 R2, 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
        - F2 R2 U' F2 U // no good
- On inverse: no variants with lower bound small enough.

Skeleton #5 based on corner solution U2 B2 D R2 U' R2 U R2 U2 B2 D' F2. L=12, 2 spare moves. FD corners on normal, FV corners on inverse.

- U2 B2 D F2 L2 U
    - After R2, 1qt edges will be FD (good) and RH (good): +1+0+0(+0)
        - R2 U L2 U2 B2 D' // no good
- 5 more near-miss HTRs
    - (B2 D L2 F2 U2 B2 D)
        - After (F2), 1qt edges will be FV (good) and RH (good), fr=1: +1+0+0(+1)
            - (F2 U B2 U') // no good
    - (F2 U F2 L2 U2 R2 U)
        - After (L2), 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - (L2 U' L2 U) // no good
    - (F2 U F2 U2 R2 U')
        - After (R2), 1qt edges will be FV (good) and RV (good), fr=1: +0+0+0(+2)
            - (R2 U' R2 U') // no good
    - (F2 U' R2 B2 U2 F2 U')
        - After (L2), 1qt edges will be FV (good) and RH (good): +1+0+0(+0)
            - (L2 U' L2 U) // no good
    - (F2 U' R2 U2 F2 U)
        - After (R2), 1qt edges will be FV (good) and RV (good), fr=1: +0+0+0(+2)
            - (R2 U' R2 U') // no good

Skeleton #6 based on corner solution L2 U' R2 U B2 U' F2 U F2 D' L2 D'. L=12, 2 spare moves. HH corners on normal, RD corners on inverse.

- (U) R2 D' B2 L2 D' F2 D
    - After B2, 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
        - B2 U' F2 U' // no good
- Linearly: no variants with lower bound small enough and a move left after HTR.
- On inverse: no variants with lower bound small enough.

Skeleton #7 based on corner solution L2 U R2 D' F2 D F2 U' F2 U R2 U'. L=12, 2 spare moves. HH corners on normal, RD corners on inverse.

- With the premove (U): no variants with lower bound small enough.
- L2 U R2 D' B2 U F2 U'
    - After B2 L2, 1qt edges will be RH (good) and FH (good): +0+1+0(+0)
        - B2 L2 U' R2 U // no good
- On inverse: no variants with lower bound small enough.
- 2 more near-miss HTRs
    - L2 U L2 U' L2 F2 D' L2 U
        - After B2, 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - B2 U' R2 U // no good
    - R2 D R2 U' F2 D B2 D'
        - After B2 R2, 1qt edges will be RH (good) and FH (good): +0+1+0(+0)
            - B2 R2 U' L2 U // no good

Skeleton #8 based on corner solution U L2 U R2 D F2 U' L2 U R2 D F2 L2. L=12, 2 spare moves. FD corners on normal, HH corners on inverse.

- No variants with lower bound small enough.

Optimal is 15. Found none.

## 2c3

### 2c3, scramble 1

`R' U' F R' F U2 D B R2 F2 D U2 B2 L' D2 F2 B2 R' L2 B2 U2 R2 U2 R' U' F`

2c3 2e, goal 13.

Skeleton #1 based on corner solution U2 B2 U L2 U' L2 U F2. L=8, 5 spare moves. FD corners on normal, FV corners on inverse.

- U2 B2 U
    - After F2 R2, 1qt edges will be FD (good) and RV (bad): +0+1+0(+3)
        - F2 R2 U R2 U' // no good
- **U2 L2 F2 U'**
    - After L2, 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
        - **L2 U F2 B2 R2 F2 D B2 // 12**
- **(B2 D')**
    - After (L2), 1qt edges will be FH (bad) and RV (good): +0+0+0(+3)
        - **(L2 U B2 U' R2 B2 R2 F2 R2 U2) // 12**
    - After (F2 R2 F2 B2), 1qt edges will be FV (good) and RV (good): +0+3+0(+1)
        - **(F2 R2 F2 B2 U' L2 U F2 L2 U2) // 12**
- **(R2 F2 U)**
    - After (R2 B2), 1qt edges will be FV (good) and RH (good): +1+1+0(+0)
        - **(R2 B2 U B2 U' R2 L2 B2 U2) // 12**
- 14 more near-miss HTRs
    - (B2 D')
        - After (B2 L2 U2 F2 B2), 1qt edges will be FV (good) and RV (good): +0+4+0(+1)
            - (B2 L2 U2 F2 B2 U F2 U) // no good
    - (B2 D)
        - After (F2 R2 U2 B2), 1qt edges will be FV (good) and RD (bad), fr=1: +0+3+0(+2)
            - (F2 R2 U2 B2 U B2 U) // no good
    - (F2 U')
        - After (F2 L2 F2 B2), 1qt edges will be FV (good) and RV (good): +0+3+1(+1)
            - (F2 L2 F2 B2 U' L2 F2 D') // no good
    - (L2 F2 U')
        - After (B2 U2 B2), 1qt edges will be FV (good) and RH (good), fr=1: +1+2+1(+1)
            - (B2 U2 B2 U L2 F2 D) // no good
    - (L2 F2 U)
        - After (B2), 1qt edges will be FV (good) and RH (good), fr=1: +1+0+3(+1)
            - (B2 U L2 F2 U2 L2 D') // no good
    - (R2 B2 U)
        - After (L2), 1qt edges will be FD (bad) and RH (good): +1+0+1(+3)
            - (L2 U' L2 B2 U) // no good
    - (R2 F2 U')
        - After (F2 U2 R2 B2), 1qt edges will be FV (good) and RH (good), fr=1: +1+3+0(+1)
            - (F2 U2 R2 B2 U' F2 U) // no good
    - (R2 F2 U)
        - After (R2 B2), 1qt edges will be FV (good) and RH (good), fr=1: +1+1+2(+1)
            - (R2 B2 U' B2 U2 B2 U) // no good
    - F2 U2 B2 U
        - After R2 U2 B2 L2, 1qt edges will be FD (good) and RD (good): +1+3+0(+1)
            - R2 U2 B2 L2 U' R2 U // no good
    - F2 U2 B2 U'
        - After B2 L2, 1qt edges will be FD (good) and RD (good): +1+1+2(+1)
            - B2 L2 U' R2 U2 L2 U' // no good
    - U2 B2 U'
        - After L2 F2 R2 U2 F2, 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - L2 F2 R2 U2 F2 U L2 U' // no good
    - U2 L2 B2 U'
        - After R2 F2, 1qt edges will be FH (bad) and RH (good): +1+1+0(+3)
            - R2 F2 U' F2 U // no good
    - U2 L2 F2 U'
        - After L2, 1qt edges will be FD (good) and RH (good): +1+0+1(+0)
            - L2 U L2 F2 U' // no good
    - U2 R2 F2 D'
        - After R2 F2, 1qt edges will be FD (good) and RV (bad): +1+1+0(+3)
            - R2 F2 U' B2 U // no good

Skeleton #2 based on corner solution F2 U' L2 U L2 U' F2 U2. L=8, 5 spare moves. FV corners on normal, FD corners on inverse.

- **F2 U'**
    - After B2 L2, 1qt edges will be FV (good) and RV (good): +0+1+0(+1)
        - **B2 L2 U' B2 U B2 L2 U2 R2 L2 // 12**
    - After B2 L2, 1qt edges will be FV (good) and RV (good), fr=1: +0+1+2(+2)
        - B2 L2 U B2 U2 B2 U // no good
- **(U2 B2 U)**
    - After (B2), 1qt edges will be FD (good) and RD (good): +0+0+1(+1)
        - **(B2 U' R2 B2 U R2 L2 U2 F2 L2) // 13**
- 14 more near-miss HTRs
    - (B2 U2 F2 D')
        - After (B2), 1qt edges will be FD (good) and RH (good): +1+0+2(+0)
            - (B2 U L2 U2 L2 U) // no good
    - (B2 U2 F2 D)
        - After (F2 U2 F2), 1qt edges will be FD (good) and RH (good): +1+2+0(+0)
            - (F2 U2 F2 U R2 U') // no good
    - (F2 U2 B2 U)
        - After (B2 U2 F2), 1qt edges will be FD (good) and RD (good): +1+2+1(+1)
            - (B2 U2 F2 U R2 B2 U) // no good
    - (U2 B2 U)
        - After (L2 F2), 1qt edges will be FH (bad) and RD (good): +0+1+1(+3)
            - (L2 F2 U L2 B2 D') // no good
    - (U2 F2 D')
        - After (L2 U2 B2 U2 B2 L2), 1qt edges will be FD (good) and RH (good): +0+5+0(+0)
            - (L2 U2 B2 U2 B2 L2 U' R2 U') // no good
    - (U2 F2 D)
        - After (F2 U2 R2 F2 R2), 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - (F2 U2 R2 F2 R2 U' L2 U') // no good
    - (U2 R2 B2 U')
        - After (F2 R2), 1qt edges will be FH (bad) and RH (good): +1+1+0(+3)
            - (F2 R2 U' F2 U) // no good
    - B2 U'
        - After R2 B2 R2 L2, 1qt edges will be FV (good) and RV (good): +0+3+1(+1)
            - R2 B2 R2 L2 U' F2 R2 D' // no good
    - F2 U
        - After L2 U2 B2 L2, 1qt edges will be FV (good) and RV (good), fr=1: +0+3+0(+2)
            - L2 U2 B2 L2 U B2 U' // no good
    - L2 B2 D
        - After L2 B2, 1qt edges will be FV (good) and RH (good): +1+1+2(+0)
            - L2 B2 U F2 B2 L2 D // no good
    - L2 B2 D'
        - After F2 U2 R2 F2, 1qt edges will be FV (good) and RH (good), fr=1: +1+3+0(+1)
            - F2 U2 R2 F2 U' L2 U // no good
    - L2 F2 U
        - After F2, 1qt edges will be FD (bad) and RH (good): +1+0+1(+3)
            - F2 U' L2 F2 U' // no good
    - R2 B2 U
        - After R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+3(+1)
            - R2 U R2 F2 U2 L2 D // no good
    - R2 B2 U'
        - After L2 U2 R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+2+1(+1)
            - L2 U2 R2 U R2 F2 D' // no good

Skeleton #3 based on corner solution L2 U2 B2 U' R2 U B2 U R2 U2 F2. L=11, 2 spare moves. DD corners on normal, DD corners on inverse.

- L2 U2 F2 D'
    - After R2, 1qt edges will be FV (good) and RD (good): +0+0+0(+0)
        - R2 U F2 U' // no good
- **B2 U2 F2 R2 D**
    - After R2, 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
        - **R2 U F2 U' B2 R2 D2 L2 // 13**
- **(L2 U2 L2 F2 D)**
    - After (L2), 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
        - **(L2 U' F2 U' R2 F2 U2 B2) // 13**
- 5 more near-miss HTRs
    - (B2 L2 U2 L2 D)
        - After (F2), 1qt edges will be FV (good) and RD (good): +1+0+0(+0)
            - (F2 U' R2 U') // no good
    - (B2 U2 F2 L2 D)
        - After (R2), 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - (R2 U F2 U') // no good
    - (B2 U2 L2 D')
        - After (B2), 1qt edges will be FD (good) and RD (good): +0+0+0(+2)
            - (B2 U' L2 U') // no good
    - L2 U2 F2 D
        - After L2 U2 L2, 1qt edges will be FV (good) and RD (good): +0+2+0(+0)
            - L2 U2 L2 U' B2 U' // no good
    - U2 F2 U2 L2 D
        - After L2, 1qt edges will be FV (good) and RD (good): +1+0+0(+0)
            - L2 U B2 U' // no good

Skeleton #4 based on corner solution D2 F2 U' R2 U' D' F2 D L2 D B2. L=11, 2 spare moves. FV corners on inverse.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution D' U' L2 U L2 U' B2 U L2. L=9, 4 spare moves. HH corners on inverse.

- D' (B2 U' F2 D)
    - After (R2 B2), 1qt edges will be RV (bad) and FH (good): +0+1+0(+3)
        - (R2 B2 U F2 U') // no good
- On inverse, linearly: no variants with lower bound small enough and a move left after HTR.
- 4 more near-miss HTRs
    - D' (F2 D' B2 U)
        - After (L2 B2 L2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (L2 B2 L2 B2 U B2 U') // no good
    - D' (F2 D' F2 U)
        - After (F2 R2 F2 R2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 R2 F2 R2 U B2 U') // no good
    - D' (L2 F2 D R2 U')
        - After (F2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - (F2 U R2 F2 U') // no good
    - D' (R2 B2 U L2 D')
        - After (B2 R2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (B2 R2 U' L2 U') // no good

Skeleton #6 based on corner solution B2 D' U' L2 U' R2 U' F2 U R2. L=10, 3 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution U2 L2 F2 D' L2 U D' L2 D' R2 D B2. L=11, 2 spare moves. FV corners on inverse.

- (F2 U' R2 U B2 D)
    - After (F2 B2), 1qt edges will be FV (good) and RH (good): +0+2+0(+0)
        - (F2 B2 U' R2 U) // no good

Skeleton #8 based on corner solution F2 U' L2 U L2 U' B2 U D. L=9, 4 spare moves. HH corners on normal.

- (U') F2 D' R2 B2 U'
    - After R2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
        - R2 U R2 F2 D' // no good
- Linearly: no variants with lower bound small enough and a move left after HTR.

Optimal is 12. Found 12 on skeleton #1.

### 2c3, scramble 2

`R' U' F D' F2 L2 B2 D' B2 U2 R2 U2 R2 U' R' B L U L D' R' F' R' U' F`

2c3 6e, goal 13.

Skeleton #1 based on corner solution U F2 U' F2 U'. L=5, 8 spare moves. HH corners on normal, HH corners on inverse.

- **(D)**
    - After U2 F2 L2 F2, 1qt edges will be FD (good) and RD (good): +4+2(+1)
        - **U2 F2 L2 F2 U F2 B2 R2 D F2 R2 // 12**
    - After U2 F2 B2, 1qt edges will be FD (good) and RH (good): +3+4(+0)
        - U2 F2 B2 U' F2 R2 F2 L2 B2 D' // no good
- **(D')**
    - After R2 L2, 1qt edges will be FV (good) and RH (good): +2+0(+0)
        - **R2 L2 U R2 U R2 U2 R2 B2 D2 R2 F2 // 13**
    - After R2 L2, 1qt edges will be FV (good) and RH (good), fr=1: +2+2(+1)
        - **R2 L2 U' L2 U2 R2 U' R2 L2 B2 D2 F2 // 13**
- **U**
    - After R2 L2 B2, 1qt edges will be RD (bad) and FH (good): +0+2+3(+3)
        - **R2 L2 B2 U' R2 F2 L2 F2 D F2 L2 B2 // 13**
        - **R2 L2 B2 U' R2 B2 L2 B2 D B2 L2 F2 // 13**
- **U**
    - After (F2 R2 B2), 1qt edges will be FD (good) and RH (good): +3+3(+0)
        - **(F2 R2 B2 U' L2 B2 L2 F2 D B2 R2 L2) // 13**
    - After (B2 R2 F2), 1qt edges will be FD (good) and RH (good): +3+3(+0)
        - **(B2 R2 F2 U' R2 B2 R2 F2 D B2 R2 L2) // 13**
- **(D)**
    - After (R2 F2), 1qt edges will be RV (bad) and FH (good): +0+1+2(+3)
        - **(R2 F2 U' B2 R2 L2 D' F2 L2 F2 U2) // 12**
- **(D')**
    - After (F2 U2 F2 R2 L2), 1qt edges will be RH (good) and FH (good): +0+4+2(+0)
        - **(F2 U2 F2 R2 L2 U L2 U2 R2 U L2 R2) // 13**
    - After (R2 L2 B2 U2 F2), 1qt edges will be RH (good) and FH (good): +0+4+2(+0)
        - **(R2 L2 B2 U2 F2 U R2 U2 L2 U R2 L2) // 13**
    - After (F2 L2 U2 F2 R2 U2 R2), 1qt edges will be RH (good) and FH (good): +0+6+0(+0)
        - **(F2 L2 U2 F2 R2 U2 R2 U' L2 U' L2 R2) // 13**
    - After (F2 R2 U2 F2 L2 U2 L2), 1qt edges will be RH (good) and FH (good): +0+6+0(+0)
        - **(F2 R2 U2 F2 L2 U2 L2 U' L2 U' L2 R2) // 13**
- 5 more near-miss HTRs
    - (D')
        - After (F2 B2 U2 B2), 1qt edges will be RH (good) and FH (good): +0+3+4(+0)
            - (F2 B2 U2 B2 U F2 L2 F2 R2 B2 D') // no good
    - (D)
        - After (L2 B2), 1qt edges will be RV (bad) and FH (good): +0+1+4(+3)
            - (L2 B2 U' R2 U2 B2 L2 B2 U') // no good
    - U
        - After F2, 1qt edges will be RD (bad) and FH (good): +0+0+3(+3)
            - F2 U' B2 R2 F2 R2 D' // no good
    - U
        - After (F2 L2 F2), 1qt edges will be FD (good) and RH (good): +3+3(+0)
            - (F2 L2 F2 U' F2 L2 B2 L2 U') // no good
    - U'
        - After B2 L2 B2 U2 R2, 1qt edges will be RH (good) and FD (bad): +0+4+1(+3)
            - B2 L2 B2 U2 R2 U B2 L2 D' // no good

Skeleton #2 based on corner solution U2 F2 U F2 D R2 D B2. L=8, 5 spare moves. FD corners on normal, FV corners on inverse.

- U2 B2 D
    - After F2 U2 R2 B2 R2, 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
        - F2 U2 R2 B2 R2 U F2 U' // no good
- 6 more near-miss HTRs
    - (F2 D')
        - After (L2 F2 L2 B2 R2), 1qt edges will be FV (good) and RH (good): +0+4+0(+0)
            - (L2 F2 L2 B2 R2 U' F2 U') // no good
    - (F2 D)
        - After (B2 U2 L2 B2), 1qt edges will be FD (bad) and RH (good), fr=1: +0+3+0(+2)
            - (B2 U2 L2 B2 U' B2 U') // no good
    - (L2 B2 U)
        - After (F2 B2 R2), 1qt edges will be FV (good) and RH (good): +1+2+1(+0)
            - (F2 B2 R2 U B2 R2 D') // no good
    - (L2 F2 D)
        - After (F2 R2), 1qt edges will be FV (good) and RV (good): +1+1+2(+1)
            - (F2 R2 U' B2 R2 L2 D') // no good
    - U2 B2 D'
        - After L2 U2 B2 U2 F2 L2, 1qt edges will be FD (good) and RH (good): +0+5+0(+0)
            - L2 U2 B2 U2 F2 L2 U B2 U' // no good
    - U2 F2 U
        - After L2 B2, 1qt edges will be FD (good) and RD (good): +0+1+3(+1)
            - L2 B2 U' R2 B2 R2 L2 D // no good

Skeleton #3 based on corner solution U2 R2 U F2 U R2 U R2. L=8, 5 spare moves. RD corners on normal, RV corners on inverse.

- U2 R2 U
    - After F2, 1qt edges will be RD (good) and FD (good): +0+0+2(+1)
        - F2 U R2 F2 B2 D // no good
- 5 more near-miss HTRs
    - (L2 D')
        - After (F2 B2 R2), 1qt edges will be RD (bad) and FH (good): +0+2+0(+3)
            - (F2 B2 R2 U' F2 U') // no good
    - (L2 D)
        - After (F2 U2 L2 U2 R2 B2), 1qt edges will be RV (good) and FH (good): +0+5+0(+0)
            - (F2 U2 L2 U2 R2 B2 U' F2 U) // no good
    - (R2 U')
        - After (F2 R2), 1qt edges will be RV (good) and FV (good): +0+1+3(+1)
            - (F2 R2 U L2 F2 R2 L2 D') // no good
    - U2 L2 U
        - After B2 L2, 1qt edges will be RH (bad) and FD (good): +0+1+1(+3)
            - B2 L2 U' B2 L2 D' // no good
    - U2 R2 U'
        - After R2 U2 B2 U2 F2 R2, 1qt edges will be RD (good) and FH (good): +0+5+0(+0)
            - R2 U2 B2 U2 F2 R2 U L2 U' // no good

Skeleton #4 based on corner solution U F2 U B2 D U R2 D. L=8, 5 spare moves. HH corners on normal, HH corners on inverse.

- With the premove (D'): no variants with lower bound small enough.
- Linearly: no variants with lower bound small enough.
- U (D' F2 U)
    - After (R2 L2), 1qt edges will be FV (bad) and RH (good), fr=1: +0+2+0(+3)
        - (R2 L2 U R2 U) // no good

Skeleton #5 based on corner solution U' F2 U D R2 U R2 D'. L=8, 5 spare moves. HH corners on normal, HH corners on inverse.

- (D) U' B2 U
    - After R2 L2, 1qt edges will be FV (bad) and RH (good), fr=1: +0+2+0(+3)
        - R2 L2 U R2 U' // no good
- On inverse, with the premove U': no variants with lower bound small enough.
- On inverse, linearly: no variants with lower bound small enough.

Skeleton #6 based on corner solution U F2 U' L2 U D' F2 L2 D'. L=8, 5 spare moves. HH corners on normal, HH corners on inverse.

- With the premove (D): no variants with lower bound small enough.
- U F2 U' L2 U
    - After B2 R2 F2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
        - B2 R2 F2 U F2 U // no good
- 5 more near-miss HTRs
    - U (D B2 R2 U')
        - After (R2 B2 L2), 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - (R2 B2 L2 U' F2 L2 D') // no good
    - U (D F2 L2 U)
        - After (B2 R2 F2), 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - (B2 R2 F2 U F2 L2 D') // no good
    - U (D R2 D')
        - After (F2 R2 B2), 1qt edges will be FD (good) and RH (good): +0+3+2(+0)
            - (F2 R2 B2 U' F2 B2 R2 D) // no good
    - U (D R2 D)
        - After (F2 R2 F2), 1qt edges will be FD (good) and RD (good): +0+3+0(+1)
            - (F2 R2 F2 U F2 U) // no good
    - U F2 U' R2 U
        - After B2 L2 F2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - B2 L2 F2 U B2 U // no good

Skeleton #7 based on corner solution U R2 U D' L2 D F2 R2 U'. L=8, 5 spare moves. HH corners on normal, HH corners on inverse.

- **(D) U R2 U'**
    - After F2 L2 B2, 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
        - **F2 L2 B2 U' B2 U' B2 L2 R2 // 13**
    - After F2 L2 B2, 1qt edges will be FD (good) and RH (good): +0+3+2(+0)
        - F2 L2 B2 U' R2 L2 F2 D // no good
- On inverse, with the premove U: no variants with lower bound small enough.
- 6 more near-miss HTRs
    - (D B2 U L2 U')
        - After (F2 R2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 R2 B2 U' F2 U') // no good
    - (D F2 U B2 U)
        - After (F2 B2 R2 L2), 1qt edges will be RH (good) and FH (good): +0+4+0(+0)
            - (F2 B2 R2 L2 U' R2 U) // no good
    - (D F2 U F2 U)
        - After (F2 B2 R2 L2), 1qt edges will be RH (good) and FH (good): +0+4+0(+0)
            - (F2 B2 R2 L2 U' R2 U) // no good
    - (D) U B2 R2 U'
        - After B2 L2 F2, 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - B2 L2 F2 U' F2 R2 D // no good
    - (D) U F2 L2 U
        - After L2 B2 R2, 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - L2 B2 R2 U F2 R2 D // no good
    - (D) U R2 U
        - After F2 L2 F2, 1qt edges will be FD (good) and RD (good): +0+3+0(+1)
            - F2 L2 F2 U L2 U' // no good

Skeleton #8 based on corner solution U F2 U' F2 U' F2 U D' L2. L=9, 4 spare moves. FD corners on normal.

- U F2 U' B2 D'
    - After R2 B2, 1qt edges will be FD (good) and RH (good): +0+1+3(+0)
        - R2 B2 U B2 R2 F2 D' // no good

Optimal is 12. Found 12 on skeleton #1.

### 2c3, scramble 3

`R' U' F D F2 L' B2 R2 U2 R' D2 R' F2 U2 R F' R' B2 R' U' R D' R' U' F`

2c3 6e, goal 13.

Skeleton #1 based on corner solution U F2 U R2 U F2 R2. L=6, 7 spare moves. FD corners on normal, HH corners on inverse.

- U
    - After R2 B2 R2 F2 R2, 1qt edges will be FD (good) and RH (good): +0+4+3(+0)
        - R2 B2 R2 F2 R2 U' R2 B2 U2 L2 U' // no good
- **U'**
    - After L2 F2 U2 L2, 1qt edges will be FD (good) and RD (good): +0+3+3(+1)
        - **L2 F2 U2 L2 U R2 B2 R2 L2 D F2 L2 // 13**
    - After R2 B2 U2 F2 B2 L2, 1qt edges will be FD (good) and RD (good): +0+5+1(+1)
        - **R2 B2 U2 F2 B2 L2 U R2 F2 D B2 R2 // 13**
- **U'**
    - After (L2 F2), 1qt edges will be FD (bad) and RV (good), fr=1: +1+1(+2)
        - **(L2 F2 U' L2 F2 D' R2 F2 B2 D2 B2 R2) // 13**
    - After (L2 F2), 1qt edges will be FD (bad) and RV (good), fr=1: +1+3(+2)
        - **(L2 F2 U' F2 B2 L2 B2 D' L2 U2 F2 L2) // 13**
- 9 more near-miss HTRs
    - (B2 U')
        - After (R2 B2 U2 B2 L2), 1qt edges will be RH (good) and FH (good): +0+4+2(+0)
            - (R2 B2 U2 B2 L2 U' R2 L2 B2 D) // no good
    - (B2 U)
        - After (R2 U2 B2 U2 F2), 1qt edges will be RH (good) and FH (good): +0+4+0(+0)
            - (R2 U2 B2 U2 F2 U L2 U) // no good
    - (L2 F2 U')
        - After (L2 F2), 1qt edges will be RH (good) and FH (good): +1+1+4(+0)
            - (L2 F2 U' R2 B2 U2 F2 R2 D') // no good
    - (L2 F2 U)
        - After (R2 F2 U2 F2 L2), 1qt edges will be RH (good) and FH (good): +1+4+1(+0)
            - (R2 F2 U2 F2 L2 U R2 B2 U) // no good
    - (R2 B2 U')
        - After (R2), 1qt edges will be RH (good) and FH (good): +1+0+3(+0)
            - (R2 U R2 B2 U2 R2 D') // no good
    - (R2 B2 U)
        - After (L2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+2+3(+0)
            - (L2 U2 R2 U R2 B2 R2 L2 D) // no good
    - (R2 F2 D)
        - After (F2 B2 R2 U2 F2 R2), 1qt edges will be RH (good) and FH (good): +1+5+0(+0)
            - (F2 B2 R2 U2 F2 R2 U' R2 U) // no good
    - U
        - After (B2), 1qt edges will be FH (bad) and RD (good), fr=1: +0+3(+3)
            - (B2 U L2 F2 R2 L2 U') // no good
    - U'
        - After R2 F2 U2 R2 F2 B2, 1qt edges will be FD (good) and RD (good): +0+5+1(+1)
            - R2 F2 U2 R2 F2 B2 U F2 R2 D' // no good

Skeleton #2 based on corner solution L2 U' R2 U' F2 R2 U. L=6, 7 spare moves. HH corners on normal, RD corners on inverse.

- With the premove (U'): no variants with lower bound small enough.
- L2 U'
    - After F2 U2 L2 U2 L2, 1qt edges will be RH (good) and FD (bad): +0+4+0(+3)
        - F2 U2 L2 U2 L2 U' R2 U' // no good
- 8 more near-miss HTRs
    - (U')
        - After (F2 L2 B2 L2 F2), 1qt edges will be RD (good) and FH (good): +0+4+3(+0)
            - (F2 L2 B2 L2 F2 U B2 U2 L2 F2 U) // no good
    - (U)
        - After (R2 F2 L2 F2 U2 F2), 1qt edges will be RD (good) and FH (good): +0+5+1(+0)
            - (R2 F2 L2 F2 U2 F2 U' R2 B2 U') // no good
    - B2 R2 D'
        - After F2 U2 F2 L2 B2 R2, 1qt edges will be RH (good) and FH (good): +1+5+0(+0)
            - F2 U2 F2 L2 B2 R2 U L2 U' // no good
    - F2 L2 U
        - After F2, 1qt edges will be RH (good) and FH (good): +1+0+5(+0)
            - F2 U F2 U2 B2 L2 U2 B2 D // no good
    - F2 L2 U'
        - After B2 U2 F2, 1qt edges will be RH (good) and FH (good): +1+2+3(+0)
            - B2 U2 F2 U F2 B2 U2 L2 D' // no good
    - F2 R2 U
        - After R2, 1qt edges will be RD (bad) and FH (good): +1+0+3(+3)
            - R2 U' F2 R2 U2 B2 D // no good
    - L2 U
        - After F2 R2 F2 R2 B2 U2 R2, 1qt edges will be RH (good) and FH (good): +0+6+0(+0)
            - F2 R2 F2 R2 B2 U2 R2 U F2 U' // no good
    - R2 U
        - After B2 R2 F2 L2 U2 L2, 1qt edges will be RH (good) and FH (good): +0+5+1(+0)
            - B2 R2 F2 L2 U2 L2 U' R2 F2 D' // no good

Skeleton #3 based on corner solution B2 D' L2 U' B2 D' L2. L=7, 6 spare moves. RD corners on normal, FD corners on inverse.

- B2 D'
    - After B2 U2 F2 R2 U2 R2 B2, 1qt edges will be RD (good) and FH (good): +0+6+0(+0)
        - B2 U2 F2 R2 U2 R2 B2 U' R2 U // no good
- 7 more near-miss HTRs
    - (B2 R2 U')
        - After (L2), 1qt edges will be FD (good) and RD (good): +1+0+3(+1)
            - (L2 U F2 L2 U2 B2 D') // no good
    - (F2 L2 U)
        - After (L2 F2 U2 L2), 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - (L2 F2 U2 L2 U' F2 R2 D') // no good
    - (R2 D')
        - After (R2 U2 F2 R2), 1qt edges will be FD (good) and RD (good): +0+3+2(+1)
            - (R2 U2 F2 R2 U F2 B2 L2 D) // no good
    - (R2 D)
        - After (B2 R2 F2 L2 F2), 1qt edges will be FD (good) and RH (good): +0+4+2(+0)
            - (B2 R2 F2 L2 F2 U' R2 U2 L2 U) // no good
    - B2 D
        - After R2 U2 L2, 1qt edges will be RD (good) and FH (good): +0+2+2(+0)
            - R2 U2 L2 U L2 F2 B2 D // no good
    - F2 U
        - After B2 L2 U2 F2, 1qt edges will be RD (good) and FD (good): +0+3+1(+1)
            - B2 L2 U2 F2 U' R2 B2 U' // no good
    - F2 U'
        - After L2, 1qt edges will be RD (good) and FD (good): +0+0+5(+1)
            - L2 U R2 L2 F2 U2 L2 B2 D // no good

Skeleton #4 based on corner solution U F2 U R2 U F2 L2 U D'. L=8, 5 spare moves. HH corners on normal.

- No variants with lower bound small enough and a move left after HTR.

Skeleton #5 based on corner solution U F2 U R2 U' R2 U D R2 B2 U2. L=10, 3 spare moves. FV corners on normal.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U F2 U R2 U F2 U D' F2. L=9, 4 spare moves. RD corners on normal.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution U F2 U B2 D U' B2 D' F2. L=9, 4 spare moves. FD corners on normal, HH corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution U F2 U' L2 U D B2 D' F2 R2. L=9, 4 spare moves. FD corners on normal, HH corners on inverse.

- U L2 B2 D F2 U'
    - After B2 R2 F2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
        - B2 R2 F2 U B2 U' // no good
- On inverse, with the premove U: no variants with lower bound small enough.
- 1 more near-miss HTR
    - U R2 B2 D B2 U'
        - After F2 L2 B2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - F2 L2 B2 U F2 U' // no good

Optimal is 13. Found 13 on skeleton #1.

### 2c3, scramble 4

`R' U' F R2 D2 B U F U2 F D' B2 D2 B2 L' U2 L' D2 L F' R D R' U' F`

2c3 6e, goal 13.

Skeleton #1 based on corner solution U2 R2 U' B2 D' F2 D'. L=7, 6 spare moves. HH corners on normal, RV corners on inverse.

- (D)
    - After L2 U2 R2, 1qt edges will be RH (bad) and FH (good), fr=1: +1+2(+3)
        - L2 U2 R2 U F2 R2 L2 D // no good
- **U2 F2 L2 U**
    - After L2 B2, 1qt edges will be RH (good) and FD (bad): +1+1+1(+3)
        - **L2 B2 U' F2 L2 U L2 F2 R2 // 13**
- 6 more near-miss HTRs
    - (D')
        - After (F2 B2 U2 R2), 1qt edges will be RH (bad) and FH (good): +0+3+0(+3)
            - (F2 B2 U2 R2 U B2 U) // no good
    - (D)
        - After (L2 U2 F2 B2), 1qt edges will be RH (bad) and FH (good): +0+3+0(+3)
            - (L2 U2 F2 B2 U' F2 U) // no good
    - U2 F2 L2 U
        - After L2 B2, 1qt edges will be RH (good) and FD (bad): +1+1+1(+3)
            - L2 B2 U' B2 R2 D' // no good
    - U2 F2 R2 D
        - After R2 B2 R2 F2 R2, 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - R2 B2 R2 F2 R2 U B2 U // no good
    - U2 F2 R2 D'
        - After B2 R2 F2 U2 L2, 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - B2 R2 F2 U2 L2 U' B2 U // no good
    - U2 L2 U'
        - After R2 F2 L2 F2, 1qt edges will be RH (good) and FH (good): +0+3+2(+0)
            - R2 F2 L2 F2 U R2 L2 F2 D // no good

Skeleton #2 based on corner solution U' F2 D B2 D L2. L=6, 7 spare moves. RD corners on normal, HH corners on inverse.

- **U'**
    - After L2 F2, 1qt edges will be RD (good) and FH (good): +0+1+4(+0)
        - L2 F2 U' B2 U2 L2 F2 R2 D' // no good
        - **L2 F2 U' B2 U2 R2 F2 L2 D' L2 B2 F2 // 13**
- **U'**
    - After (F2 B2 R2), 1qt edges will be FD (good) and RD (good): +2+4(+1)
        - **(F2 B2 R2 U F2 R2 B2 U2 L2 D B2 R2) // 13**
- **(L2 U')**
    - After (B2 L2), 1qt edges will be RH (good) and FH (good): +0+1+3(+0)
        - **(B2 L2 U F2 L2 F2 B2 D' F2 B2 U2) // 13**
    - After (R2 L2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+3+1(+0)
        - **(R2 L2 B2 R2 U B2 L2 D' F2 B2 U2) // 13**
- **(B2 R2 D)**
    - After (R2 B2 U2 F2 B2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
        - **(R2 B2 U2 F2 B2 U R2 U L2 R2) // 13**
- **(B2 R2 D')**
    - After (F2 B2 U2 L2 B2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
        - **(F2 B2 U2 L2 B2 U' L2 U R2 L2) // 13**
- 8 more near-miss HTRs
    - (B2 R2 D')
        - After (F2 U2 L2 B2), 1qt edges will be RH (good) and FH (good): +1+3+2(+0)
            - (F2 U2 L2 B2 U' L2 U2 L2 U') // no good
    - (B2 R2 D)
        - After (L2 B2), 1qt edges will be RH (good) and FH (good): +1+1+4(+0)
            - (L2 B2 U' F2 R2 F2 B2 R2 U') // no good
    - (F2 R2 U)
        - After (F2 B2 L2), 1qt edges will be RV (bad) and FH (good): +1+2+1(+3)
            - (F2 B2 L2 U R2 B2 U') // no good
    - (L2 U')
        - After (B2 L2), 1qt edges will be RH (good) and FH (good): +0+1+4(+0)
            - (B2 L2 U B2 R2 U2 F2 B2 U') // no good
    - (L2 U)
        - After (R2 L2 U2 F2 R2), 1qt edges will be RH (good) and FH (good): +0+4+1(+0)
            - (R2 L2 U2 F2 R2 U R2 F2 D) // no good
    - (R2 D')
        - After (L2 U2 R2 F2 R2), 1qt edges will be RD (bad) and FH (good): +0+4+0(+3)
            - (L2 U2 R2 F2 R2 U' F2 U) // no good
    - U
        - After F2 U2 L2 F2, 1qt edges will be RD (good) and FH (good): +0+3+2(+0)
            - F2 U2 L2 F2 U' F2 U2 B2 U // no good
    - U'
        - After (F2 B2 R2), 1qt edges will be FD (good) and RD (good): +2+4(+1)
            - (F2 B2 R2 U' R2 B2 R2 B2 R2 U') // no good

Skeleton #3 based on corner solution U2 B2 U' B2 U' B2 U' F2 R2. L=8, 5 spare moves. FD corners on normal, FV corners on inverse.

- U2 B2 U'
    - After F2 U2 F2 R2 B2, 1qt edges will be FD (good) and RD (good): +0+4+0(+1)
        - F2 U2 F2 R2 B2 U' L2 U // no good
- **U2 L2 F2 U**
    - After F2, 1qt edges will be FD (good) and RD (good): +1+0+3(+1)
        - **F2 U F2 L2 F2 B2 U' B2 R2 // 13**
- **(L2 F2 U)**
    - After (F2 B2 R2 B2), 1qt edges will be FV (good) and RV (good): +1+3+0(+1)
        - **(F2 B2 R2 B2 U' B2 U' B2 R2 D2) // 13**
- 9 more near-miss HTRs
    - (B2 D')
        - After (F2 B2 L2), 1qt edges will be FH (bad) and RV (good): +0+2+0(+3)
            - (F2 B2 L2 U' B2 U') // no good
    - (B2 D)
        - After (B2 U2 B2 R2 U2 R2), 1qt edges will be FV (good) and RH (good): +0+5+0(+0)
            - (B2 U2 B2 R2 U2 R2 U' R2 U) // no good
    - (F2 U')
        - After (R2), 1qt edges will be FD (bad) and RH (good), fr=1: +0+0+3(+2)
            - (R2 U F2 L2 U2 B2 U') // no good
    - (L2 F2 U)
        - After (R2 F2), 1qt edges will be FV (good) and RV (good): +1+1+2(+1)
            - (R2 F2 U' F2 R2 L2 D') // no good
    - F2 U2 B2 U'
        - After B2 U2 L2 B2, 1qt edges will be FD (good) and RD (good): +1+3+0(+1)
            - B2 U2 L2 B2 U' F2 U // no good
    - U2 B2 U
        - After F2 U2 R2 B2, 1qt edges will be FD (good) and RH (good): +0+3+2(+0)
            - F2 U2 R2 B2 U L2 U2 L2 U // no good
    - U2 F2 U
        - After L2 B2 L2 U2 B2, 1qt edges will be FD (good) and RH (good): +0+4+1(+0)
            - L2 B2 L2 U2 B2 U F2 L2 U' // no good
    - U2 L2 F2 U
        - After L2 B2, 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
            - L2 B2 U' F2 L2 U // no good
    - U2 R2 F2 D
        - After F2 L2, 1qt edges will be FD (good) and RH (good): +1+1+2(+0)
            - F2 L2 U' R2 F2 B2 D' // no good

Skeleton #4 based on corner solution U2 L2 U' F2 D U' F2 U R2 B2 D'. L=10, 3 spare moves. HH corners on normal, RV corners on inverse.

- (D) U2 L2 D' R2 D
    - After F2 L2 F2, 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
        - F2 L2 F2 U B2 U // no good
- On inverse: no variants with lower bound small enough.

Skeleton #5 based on corner solution U2 R2 U B2 D U L2 U B2 D'. L=10, 3 spare moves. HH corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U' D' B2 U' B2 D' B2 U'. L=8, 5 spare moves. HH corners on inverse.

- U' (U L2 B2 D')
    - After (F2 R2 L2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
        - (F2 R2 L2 U' R2 U') // no good
- 2 more near-miss HTRs
    - (D F2 R2 U' R2 U')
        - After (B2), 1qt edges will be RH (good) and FH (good): +1+0+3(+0)
            - (B2 U' B2 R2 B2 U) // no good
    - U' (U R2 B2 D')
        - After (B2 R2 L2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (B2 R2 L2 U' L2 U') // no good

Skeleton #7 based on corner solution D2 L2 B2 D U' R2 U' F2 D' F2 U'. L=10, 3 spare moves. FV corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution L2 U' D' B2 U B2 D' B2 U'. L=9, 4 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Hard to find solutions:

Skeleton #37 based on corner solution U2 R2 U' B2 D' F2 D' B2 D U' L2. L=11, 2 spare moves. FD corners on normal.

- **U2 R2 U' B2 D' F2 D'**
    - After F2, 1qt edges will be FD (good) and RH (good): +0+0+2(+0)
        - **F2 U' F2 B2 D F2 // 13**

Optimal is 13. Found 13 on skeleton #1.

### 2c3, scramble 5

`R' U' F R2 D' R' L' B U' F' L U2 L2 D' R2 F2 U2 L2 D2 L2 U R' B R' U' F`

2c3 4e, goal 13.

Skeleton #1 based on corner solution R2 U F2 D' L2 D F2 R2. L=7, 6 spare moves. FD corners on normal, RD corners on inverse.

- R2 U
    - After B2, 1qt edges will be FH (bad) and RV (bad): +0+0+0(+5)
        - B2 U' R2 U // no good
- **L2 U**
    - After R2, 1qt edges will be FD (good) and RH (good): +0+0+6(+0)
        - **R2 U R2 L2 B2 R2 F2 U2 R2 D' F2 // 13**
        - **R2 U F2 R2 B2 R2 L2 U2 R2 D' F2 // 13**
        - **R2 U B2 R2 B2 U2 F2 B2 R2 D' B2 // 13**
- **(B2 D)**
    - After (R2 F2 B2 U2 B2 R2 B2), 1qt edges will be RD (good) and FH (good): +0+6+0(+0)
        - **(R2 F2 B2 U2 B2 R2 B2 U' R2 U' L2) // 13**
    - After (L2 U2 B2 L2 F2 R2 L2), 1qt edges will be RD (good) and FH (good): +0+6+0(+0)
        - **(L2 U2 B2 L2 F2 R2 L2 U' L2 U' R2) // 13**
    - After (L2 U2 R2 L2 F2 L2 B2), 1qt edges will be RD (good) and FH (good): +0+6+0(+0)
        - **(L2 U2 R2 L2 F2 L2 B2 U' L2 U' R2) // 13**
- **(F2 U)**
    - After (F2 B2 L2), 1qt edges will be RV (bad) and FH (good): +0+2+0(+3)
        - **(F2 B2 L2 U' F2 U' B2 R2 F2 D2 R2) // 13**
- 15 more near-miss HTRs
    - (B2 D')
        - After (F2 R2 U2 B2), 1qt edges will be RD (good) and FD (good): +0+3+2(+1)
            - (F2 R2 U2 B2 U B2 U2 B2 U) // no good
    - (B2 D)
        - After (R2 U2 B2 L2 B2), 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - (R2 U2 B2 L2 B2 U' B2 U) // no good
    - (F2 U')
        - After (F2 U2 F2 L2 U2 B2 L2), 1qt edges will be RD (good) and FH (good): +0+6+0(+0)
            - (F2 U2 F2 L2 U2 B2 L2 U F2 U) // no good
    - (F2 U)
        - After (F2 R2 F2 B2), 1qt edges will be RV (bad) and FD (good): +0+3+0(+3)
            - (F2 R2 F2 B2 U L2 U) // no good
    - (L2 B2 D')
        - After (L2 B2 L2 F2 L2), 1qt edges will be RD (good) and FH (good): +1+4+0(+0)
            - (L2 B2 L2 F2 L2 U L2 U) // no good
    - (L2 B2 D)
        - After (F2 R2 B2 U2 R2), 1qt edges will be RD (good) and FH (good): +1+4+0(+0)
            - (F2 R2 B2 U2 R2 U' R2 U) // no good
    - (L2 F2 U')
        - After (R2 F2 R2 B2 L2), 1qt edges will be RD (good) and FH (good): +1+4+0(+0)
            - (R2 F2 R2 B2 L2 U B2 U') // no good
    - (L2 F2 U)
        - After (F2 R2 B2 U2 L2), 1qt edges will be RD (good) and FH (good): +1+4+0(+0)
            - (F2 R2 B2 U2 L2 U' F2 U) // no good
    - F2 L2 U
        - After R2 L2 U2 B2, 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - R2 L2 U2 B2 U R2 B2 D // no good
    - F2 L2 U'
        - After B2 U2 R2 L2, 1qt edges will be FD (good) and RH (good): +1+3+1(+0)
            - B2 U2 R2 L2 U' R2 B2 D // no good
    - F2 R2 U
        - After F2 B2 U2 R2, 1qt edges will be FD (good) and RD (good): +1+3+1(+1)
            - F2 B2 U2 R2 U L2 B2 D' // no good
    - F2 R2 U'
        - After R2 U2 F2 B2, 1qt edges will be FD (good) and RD (good): +1+3+1(+1)
            - R2 U2 F2 B2 U' L2 B2 D' // no good
    - L2 U
        - After R2, 1qt edges will be FD (good) and RH (good): +0+0+4(+0)
            - R2 U F2 L2 F2 U2 L2 U // no good
    - L2 U'
        - After F2 B2 U2 L2, 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
            - F2 B2 U2 L2 U' F2 U // no good
    - R2 U'
        - After F2 R2 B2 U2 R2, 1qt edges will be FD (good) and RH (good): +0+4+2(+0)
            - F2 R2 B2 U2 R2 U F2 R2 L2 D // no good

Skeleton #2 based on corner solution U2 R2 U' B2 D L2 D' F2 R2 U2. L=9, 4 spare moves. FV corners on normal, RV corners on inverse.

- U2 R2 U'
    - After F2, 1qt edges will be FH (bad) and RV (good), fr=1: +0+0+2(+2)
        - F2 U' R2 U2 R2 U' // no good
- 8 more near-miss HTRs
    - (U2 L2 F2 U')
        - After (R2 U2 L2), 1qt edges will be RV (good) and FH (good), fr=1: +1+2+0(+1)
            - (R2 U2 L2 U F2 U') // no good
    - L2 U2 R2 U
        - After B2, 1qt edges will be FV (good) and RV (good): +1+0+2(+1)
            - B2 U' L2 U2 L2 U // no good
    - L2 U2 R2 U'
        - After B2 U2 B2, 1qt edges will be FV (good) and RV (good): +1+2+0(+1)
            - B2 U2 B2 U' L2 U' // no good
    - R2 U2 L2 U
        - After B2 R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - B2 R2 U' B2 U // no good
    - R2 U2 R2 U
        - After F2, 1qt edges will be FH (bad) and RV (good), fr=1: +1+0+0(+2)
            - F2 U R2 U // no good
    - U2 B2 L2 U
        - After F2, 1qt edges will be FV (good) and RV (good): +1+0+1(+1)
            - F2 U' B2 L2 U' // no good
    - U2 L2 U'
        - After F2 L2, 1qt edges will be FH (bad) and RH (good): +0+1+0(+3)
            - F2 L2 U' F2 U // no good
    - U2 R2 U
        - After F2 U2 F2, 1qt edges will be FH (bad) and RV (good), fr=1: +0+2+0(+2)
            - F2 U2 F2 U' R2 U // no good

Skeleton #3 based on corner solution L2 U B2 D U' F2 U L2 D' F2. L=10, 3 spare moves. RD corners on inverse.

- (B2 D R2 U' B2 U)
    - After (F2 R2 F2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
        - (F2 R2 F2 U B2 U) // no good
- 1 more near-miss HTR
    - (B2 D R2 U' F2 U')
        - After (B2 L2 B2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (B2 L2 B2 U' B2 U) // no good

Skeleton #4 based on corner solution F2 D U' F2 D' F2 U F2 D' R2. L=10, 3 spare moves. FD corners on inverse.

- (B2 D R2 U' R2 D)
    - After (B2 R2), 1qt edges will be FD (good) and RH (good): +0+1+2(+0)
        - (B2 R2 U R2 L2 D') // no good
- 1 more near-miss HTR
    - (F2 U B2 L2 U R2 D')
        - After (B2), 1qt edges will be FD (good) and RH (good): +1+0+2(+0)
            - (B2 U F2 B2 D') // no good

Skeleton #5 based on corner solution B2 L2 U F2 D' U' R2 U' R2 U' B2. L=10, 3 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U D' L2 B2 D' B2 U B2 D' L2. L=9, 4 spare moves. HH corners on inverse.

- U (B2 U B2 U')
    - After (R2), 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
        - (R2 U B2 U) // no good
- On inverse, linearly: no variants with lower bound small enough and a move left after HTR.
- 3 more near-miss HTRs
    - U (B2 U L2 F2 U)
        - After (R2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - (R2 U' R2 B2 D') // no good
    - U (F2 D B2 D')
        - After (L2), 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - (L2 U R2 U) // no good
    - U (F2 D R2 F2 U)
        - After (B2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - (B2 U' R2 F2 D') // no good

Skeleton #7 based on corner solution U2 R2 U F2 D' R2 U R2 U F2 L2 D. L=11, 2 spare moves. HH corners on normal, RV corners on inverse.

- No variants with lower bound small enough and a move left after HTR.

Skeleton #8 based on corner solution U' R2 D L2 D L2 D' L2 D F2 L2 U2. L=11, 2 spare moves. FV corners on normal, HH corners on inverse.

- U' B2 L2 U' F2 U'
    - After L2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+0(+1)
        - L2 U F2 U // no good
- On inverse, linearly: no variants with lower bound small enough.
- 7 more near-miss HTRs
    - U' (B2 U2 B2 D' B2 D')
        - After (L2), 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
            - (L2 U R2 U) // no good
    - U' (B2 U2 F2 U' B2 U')
        - After (R2), 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
            - (R2 U B2 U) // no good
    - U' (F2 U2 B2 D' F2 D')
        - After (R2), 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
            - (R2 U L2 U) // no good
    - U' (F2 U2 F2 U' F2 U')
        - After (L2), 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
            - (L2 U F2 U) // no good
    - U' B2 R2 D' B2 D'
        - After L2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+0(+1)
            - L2 U R2 U // no good
    - U' F2 L2 U' B2 U'
        - After R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+0(+1)
            - R2 U B2 U // no good
    - U' F2 R2 D' F2 D'
        - After R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+0+0(+1)
            - R2 U L2 U // no good

Optimal is 13. Found 13 on skeleton #1.

### 2c3, scramble 6

`R' U' F R2 F' D' R L2 U' R2 D' F' R2 U2 F2 R2 D F2 R2 F2 U R2 D' R' U' F`

2c3 4e, goal 13.

Skeleton #1 based on corner solution U2 F2 D B2 U' B2 D F2 L2. L=8, 5 spare moves. FD corners on normal, FV corners on inverse.

- U2 B2 D
    - After R2, 1qt edges will be FD (good) and RH (good): +0+0+5(+0)
        - R2 U R2 U2 L2 F2 L2 B2 D // no good
- 12 more near-miss HTRs
    - (B2 U')
        - After (F2 L2 U2 B2), 1qt edges will be FV (good) and RV (good): +0+3+0(+1)
            - (F2 L2 U2 B2 U' R2 U') // no good
    - (B2 U)
        - After (F2 R2 F2 R2 B2), 1qt edges will be FV (good) and RH (good), fr=1: +0+4+0(+1)
            - (F2 R2 F2 R2 B2 U' R2 U') // no good
    - (F2 D)
        - After (R2), 1qt edges will be FD (bad) and RV (good), fr=1: +0+0+3(+2)
            - (R2 U R2 L2 U2 B2 D') // no good
    - (L2 F2 D')
        - After (F2), 1qt edges will be FV (good) and RH (good), fr=1: +1+0+3(+1)
            - (F2 U B2 L2 F2 R2 D') // no good
    - B2 U2 B2 D'
        - After R2 B2 R2 B2, 1qt edges will be FD (good) and RD (good): +1+3+0(+1)
            - R2 B2 R2 B2 U R2 U' // no good
    - B2 U2 F2 D'
        - After B2 R2 B2 R2, 1qt edges will be FD (good) and RD (good): +1+3+0(+1)
            - B2 R2 B2 R2 U L2 U' // no good
    - F2 U2 B2 D
        - After R2 L2 U2 L2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - R2 L2 U2 L2 U' L2 U // no good
    - F2 U2 B2 D'
        - After L2 U2 R2 L2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - L2 U2 R2 L2 U R2 U // no good
    - F2 U2 F2 D'
        - After L2 F2, 1qt edges will be FV (bad) and RH (good): +1+1+0(+3)
            - L2 F2 U R2 U // no good
    - U2 B2 D'
        - After L2 U2 L2, 1qt edges will be FD (good) and RH (good): +0+2+2(+0)
            - L2 U2 L2 U F2 B2 L2 D // no good
    - U2 R2 F2 U
        - After F2 U2 F2, 1qt edges will be FD (good) and RH (good): +1+2+1(+0)
            - F2 U2 F2 U' R2 B2 D // no good
    - U2 R2 F2 U'
        - After F2, 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - F2 U' R2 B2 U2 R2 D' // no good

Skeleton #2 based on corner solution F2 U' F2 D B2 D' B2 U2 L2. L=9, 4 spare moves. DD corners on normal, FD corners on inverse.

- B2 D'
    - After F2, 1qt edges will be FV (good) and RD (good): +0+0+3(+0)
        - F2 U B2 L2 F2 R2 D // no good
- **(B2 U2 L2 U)**
    - After (L2), 1qt edges will be FD (good) and RD (good): +0+0+3(+1)
        - **(L2 U L2 U2 F2 B2 D B2 R2) // 13**
        - **(L2 U' F2 B2 U2 L2 D' F2 L2) // 13**
- 7 more near-miss HTRs
    - (B2 U2 L2 U)
        - After (L2), 1qt edges will be FD (good) and RD (good): +0+0+2(+1)
            - (L2 U L2 F2 B2 D) // no good
    - (B2 U2 R2 U)
        - After (F2 L2 B2 R2), 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
            - (F2 L2 B2 R2 U' B2 U') // no good
    - (F2 U2 L2 D)
        - After (R2 F2 L2 B2), 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
            - (R2 F2 L2 B2 U' R2 U') // no good
    - (F2 U2 R2 D)
        - After (B2 L2 F2 R2), 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
            - (B2 L2 F2 R2 U' R2 U) // no good
    - (R2 U2 B2 U')
        - After (L2 U2 R2), 1qt edges will be FD (good) and RD (good): +0+2+0(+1)
            - (L2 U2 R2 U B2 U) // no good
    - (U2 B2 U2 R2 U)
        - After (L2 U2 R2), 1qt edges will be FD (good) and RD (good): +1+2+0(+1)
            - (L2 U2 R2 U B2 U) // no good
    - (U2 L2 U2 B2 U')
        - After (L2), 1qt edges will be FD (good) and RD (good): +1+0+2(+1)
            - (L2 U L2 F2 B2 D) // no good

Skeleton #3 based on corner solution F2 U2 L2 U' L2 U' B2 U F2 U2. L=10, 3 spare moves. FV corners on normal, DD corners on inverse.

- F2 U2 L2 U'
    - After F2 L2, 1qt edges will be FH (bad) and RV (good), fr=1: +0+1+0(+2)
        - F2 L2 U R2 U // no good
- On inverse: no variants with lower bound small enough.
- 1 more near-miss HTR
    - F2 R2 U2 L2 U
        - After B2 R2, 1qt edges will be FV (good) and RV (good): +1+1+0(+1)
            - B2 R2 U L2 U' // no good

Skeleton #4 based on corner solution D' U' B2 L2 U' R2 D B2 D' L2. L=9, 4 spare moves. HH corners on inverse.

- D' (F2 D R2 U')
    - After (F2), 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
        - (F2 U' B2 U2 R2 B2 D) // no good
- On inverse, linearly: no variants with lower bound small enough.
- 2 more near-miss HTRs
    - D' (B2 U L2 U')
        - After (R2), 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - (R2 U' R2 F2 U2 R2 D) // no good
    - D' (B2 U R2 U)
        - After (F2 U2 L2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 U2 L2 B2 U R2 U') // no good

Skeleton #5 based on corner solution R2 B2 U' D' F2 D R2 U F2 U' L2. L=10, 3 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution F2 U' F2 D B2 D' B2 D U B2. L=10, 3 spare moves. RD corners on normal.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution F2 U' F2 D B2 D R2 D U R2 U2. L=11, 2 spare moves. RV corners on normal.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution F2 U' F2 D B2 D' B2 U D F2. L=10, 3 spare moves. FD corners on normal.

- No variants with lower bound small enough.

Optimal is 13. Found 13 on skeleton #2.

### 2c3, scramble 7

`R' U' F U' B2 R' D B' R' D' R2 D' F' D' L2 F2 D2 L2 B2 U B2 U B2 R' U' F`

2c3 2e, goal 13.

Skeleton #1 based on corner solution D' B2 D F2 U R2 U2 F2. L=8, 5 spare moves. DD corners on normal, HH corners on inverse.

- **D'**
    - After F2 R2 B2 R2, 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
        - **F2 R2 B2 R2 U' R2 U L2 U2 R2 F2 U2 // 13**
    - After F2 R2 B2 R2, 1qt edges will be FV (good) and RD (good): +0+3+2(+0)
        - **F2 R2 B2 R2 U L2 U2 R2 U' F2 U2 L2 // 13**
    - After F2 L2 B2 L2, 1qt edges will be FV (good) and RD (good): +0+3+2(+0)
        - F2 L2 B2 L2 U' L2 F2 B2 D' // no good
- **D'**
    - After (L2 U2 F2), 1qt edges will be FH (bad) and RH (good): +0+2(+3)
        - **(L2 U2 F2 U R2 U2 L2 U' R2 B2 R2 F2) // 13**
    - After (U2 F2 R2 U2 L2), 1qt edges will be FH (bad) and RH (good): +2+0(+3)
        - **(U2 F2 R2 U2 L2 U' R2 U R2 B2 R2 F2) // 13**
- 25 more near-miss HTRs
    - (B2 L2 U2 L2 D')
        - After (L2 F2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (L2 F2 U2 R2 U' B2 U') // no good
    - (B2 U2 F2 L2 U)
        - After (F2), 1qt edges will be RH (good) and FD (bad): +1+0+1(+3)
            - (F2 U F2 R2 U) // no good
    - (B2 U2 F2 R2 U)
        - After (R2), 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - (R2 U F2 B2 L2 D') // no good
    - (B2 U2 L2 D')
        - After (R2 B2 R2 L2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (R2 B2 R2 L2 U R2 U') // no good
    - (B2 U2 L2 D)
        - After (R2 L2 U2 L2 B2), 1qt edges will be RH (good) and FH (good): +0+4+0(+0)
            - (R2 L2 U2 L2 B2 U F2 U') // no good
    - (B2 U2 R2 U')
        - After (L2 F2), 1qt edges will be RH (good) and FH (good): +0+1+1(+0)
            - (L2 F2 U B2 R2 D') // no good
    - (F2 R2 U2 L2 U)
        - After (F2), 1qt edges will be RH (good) and FH (good): +1+0+3(+0)
            - (F2 U R2 U2 F2 L2 U) // no good
    - (F2 R2 U2 R2 U')
        - After (F2 R2 U2 B2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (F2 R2 U2 B2 U' R2 U') // no good
    - (F2 U2 L2 U')
        - After (L2 F2), 1qt edges will be RH (good) and FH (good): +0+1+3(+0)
            - (L2 F2 U F2 L2 F2 B2 D') // no good
    - (F2 U2 R2 U')
        - After (B2 L2 F2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (B2 L2 F2 B2 U F2 U') // no good
    - (F2 U2 R2 U)
        - After (F2 B2 U2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+4+0(+0)
            - (F2 B2 U2 B2 R2 U R2 U') // no good
    - (L2 B2 U2 B2 D)
        - After (R2 F2 L2 F2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (R2 F2 L2 F2 U' F2 U) // no good
    - (L2 F2 U2 B2 D)
        - After (R2), 1qt edges will be RV (bad) and FH (good): +1+0+0(+3)
            - (R2 U F2 U') // no good
    - (L2 F2 U2 F2 U)
        - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+3(+0)
            - (L2 U L2 F2 R2 F2 U) // no good
    - (L2 U2 B2 D)
        - After (R2 U2 L2), 1qt edges will be RV (bad) and FH (good): +0+2+0(+3)
            - (R2 U2 L2 U' F2 U') // no good
    - (R2 B2 U2 F2 U)
        - After (F2 L2 F2 R2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (F2 L2 F2 R2 U' R2 U') // no good
    - (R2 F2 U2 F2 U)
        - After (B2 L2 F2 L2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (B2 L2 F2 L2 U' F2 U') // no good
    - (R2 U2 R2 F2 U')
        - After (L2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (L2 U2 R2 U L2 U') // no good
    - (R2 U2 R2 F2 U)
        - After (R2), 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - (R2 U R2 U2 R2 U) // no good
    - (U2 L2 U2 B2 D)
        - After (L2 F2 R2 L2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (L2 F2 R2 L2 U L2 U') // no good
    - (U2 L2 U2 F2 U)
        - After (B2), 1qt edges will be RH (good) and FD (bad): +1+0+1(+3)
            - (B2 U' F2 L2 D) // no good
    - (U2 R2 U2 B2 U)
        - After (L2 F2), 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - (L2 F2 U B2 R2 D') // no good
    - (U2 R2 U2 F2 U)
        - After (B2 L2 F2 B2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (B2 L2 F2 B2 U F2 U') // no good
    - D
        - After B2 L2 F2 U2 R2, 1qt edges will be FV (good) and RV (good): +0+4+0(+1)
            - B2 L2 F2 U2 R2 U' R2 U' // no good
    - D'
        - After (B2 U2 F2 R2), 1qt edges will be FH (bad) and RD (good): +1+0(+3)
            - (B2 U2 F2 R2 U R2 U) // no good

Skeleton #2 based on corner solution U2 L2 U' F2 U' F2 U F2. L=8, 5 spare moves. FD corners on normal, RV corners on inverse.

- U2 R2 D'
    - After F2 U2 R2 B2 L2, 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
        - F2 U2 R2 B2 L2 U' B2 U' // no good
- **U2 F2 L2 U**
    - After R2 F2 L2 F2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
        - **R2 F2 L2 F2 U' R2 U B2 // 12**
- **(F2 U')**
    - After (L2), 1qt edges will be RV (good) and FV (good): +0+0+3(+1)
        - **(L2 U B2 R2 B2 L2 U' R2 B2 D2) // 12**
- 12 more near-miss HTRs
    - (B2 D')
        - After (L2 F2 B2), 1qt edges will be RD (bad) and FV (good): +0+2+0(+3)
            - (L2 F2 B2 U R2 U') // no good
    - (F2 U')
        - After (L2), 1qt edges will be RV (good) and FV (good): +0+0+3(+1)
            - (L2 U B2 R2 F2 R2 D') // no good
    - (L2 B2 D')
        - After (B2 U2 L2 B2), 1qt edges will be RV (good) and FH (good), fr=1: +1+3+0(+1)
            - (B2 U2 L2 B2 U' R2 U') // no good
    - (L2 B2 D)
        - After (R2 F2), 1qt edges will be RV (good) and FH (good): +1+1+2(+0)
            - (R2 F2 U F2 B2 R2 D) // no good
    - (L2 F2 U)
        - After (B2), 1qt edges will be RV (good) and FD (bad): +1+0+1(+3)
            - (B2 U' L2 F2 D') // no good
    - (R2 B2 U')
        - After (R2 U2 L2), 1qt edges will be RV (good) and FH (good), fr=1: +1+2+1(+1)
            - (R2 U2 L2 U R2 F2 U') // no good
    - (R2 B2 U)
        - After (L2), 1qt edges will be RV (good) and FH (good), fr=1: +1+0+3(+1)
            - (L2 U R2 F2 U2 L2 U) // no good
    - R2 U2 R2 D
        - After L2 F2, 1qt edges will be FD (good) and RD (good): +1+1+2(+1)
            - L2 F2 U' F2 U2 B2 U' // no good
    - R2 U2 R2 D'
        - After F2 U2 R2 B2, 1qt edges will be FD (good) and RD (good): +1+3+0(+1)
            - F2 U2 R2 B2 U' B2 U // no good
    - U2 B2 R2 D
        - After L2 F2 L2 B2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - L2 F2 L2 B2 U' L2 U' // no good
    - U2 F2 L2 U
        - After B2 R2, 1qt edges will be FH (bad) and RD (good): +1+1+0(+3)
            - B2 R2 U' R2 U // no good
    - U2 R2 D
        - After L2 U2 B2 U2 F2 R2, 1qt edges will be FD (good) and RH (good): +0+5+0(+0)
            - L2 U2 B2 U2 F2 R2 U' F2 U' // no good

Skeleton #3 based on corner solution U2 B2 D' L2 D' B2 U F2 L2 U2. L=9, 4 spare moves. FV corners on normal, FV corners on inverse.

- U2 F2 U'
    - After B2 R2, 1qt edges will be FV (good) and RV (good), fr=1: +0+1+1(+2)
        - B2 R2 U B2 L2 U' // no good
- 13 more near-miss HTRs
    - (B2 U2 B2 D')
        - After (B2 L2), 1qt edges will be FV (good) and RH (good): +1+1+0(+0)
            - (B2 L2 U R2 U') // no good
    - (F2 U2 F2 U')
        - After (F2 L2), 1qt edges will be FV (good) and RH (good): +1+1+1(+0)
            - (F2 L2 U R2 F2 U') // no good
    - (U2 B2 D')
        - After (B2 L2 U2 B2), 1qt edges will be FV (good) and RH (good): +0+3+0(+0)
            - (B2 L2 U2 B2 U' R2 U') // no good
    - (U2 B2 D)
        - After (F2 R2), 1qt edges will be FV (good) and RD (bad), fr=1: +0+1+0(+2)
            - (F2 R2 U L2 U') // no good
    - (U2 F2 U)
        - After (F2 R2), 1qt edges will be FD (bad) and RH (good), fr=1: +0+1+1(+2)
            - (F2 R2 U F2 R2 U) // no good
    - (U2 L2 B2 D')
        - After (R2 F2), 1qt edges will be FD (bad) and RH (good), fr=1: +1+1+0(+2)
            - (R2 F2 U' B2 U') // no good
    - (U2 R2 B2 U')
        - After (L2), 1qt edges will be FD (bad) and RV (good), fr=1: +1+0+1(+2)
            - (L2 U R2 B2 D) // no good
    - (U2 R2 F2 U')
        - After (R2 F2), 1qt edges will be FV (good) and RV (good), fr=1: +1+1+0(+2)
            - (R2 F2 U' F2 U) // no good
    - F2 U2 B2 D
        - After R2, 1qt edges will be FD (bad) and RH (good): +1+0+0(+3)
            - R2 U' B2 U // no good
    - F2 U2 F2 U
        - After B2 R2, 1qt edges will be FV (good) and RH (good): +1+1+1(+0)
            - B2 R2 U F2 R2 D // no good
    - U2 L2 B2 U
        - After L2, 1qt edges will be FH (bad) and RV (good), fr=1: +1+0+1(+2)
            - L2 U R2 B2 D // no good
    - U2 L2 F2 U
        - After F2, 1qt edges will be FH (bad) and RH (good), fr=1: +1+0+0(+2)
            - F2 U F2 U' // no good
    - U2 R2 B2 D'
        - After B2 U2 F2, 1qt edges will be FV (good) and RH (good): +1+2+0(+0)
            - B2 U2 F2 U' R2 U // no good

Skeleton #4 based on corner solution D' B2 D' B2 U D L2 D' R2 U2 F2. L=11, 2 spare moves. DD corners on normal, HH corners on inverse.

- D' B2 D' F2 D
    - After R2 L2, 1qt edges will be FV (good) and RD (good): +0+2+0(+0)
        - R2 L2 U F2 U' // no good
- 1 more near-miss HTR
    - D' (R2 U2 F2 U F2 U)
        - After (R2 L2), 1qt edges will be FD (good) and RH (good): +0+2+0(+0)
            - (R2 L2 U L2 U') // no good

Skeleton #5 based on corner solution D' B2 D F2 U' B2 U D B2 U2. L=10, 3 spare moves. FV corners on normal.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution D' B2 D F2 U' F2 U D B2 U2. L=10, 3 spare moves. RV corners on normal.

- D' B2 D R2 F2 U
    - After R2, 1qt edges will be RV (good) and FH (good): +1+0+2(+0)
        - R2 U F2 B2 D // no good

Skeleton #7 based on corner solution D' B2 D R2 D U' R2 D B2 U2 L2. L=11, 2 spare moves. DD corners on normal, HH corners on inverse.

- D' B2 D R2 D'
    - After R2 L2, 1qt edges will be FD (good) and RV (good): +0+2+0(+0)
        - R2 L2 U F2 U' // no good
- On inverse, with the premove D': no variants with lower bound small enough.

Skeleton #8 based on corner solution D' B2 D F2 U R2 U D R2. L=9, 4 spare moves. FD corners on normal.

- D' B2 D B2 D
    - After B2 R2, 1qt edges will be FD (good) and RH (good): +0+1+3(+0)
        - B2 R2 U' B2 L2 B2 U' // no good
- 1 more near-miss HTR
    - D' L2 B2 D' R2 U'
        - After F2, 1qt edges will be FD (good) and RH (good): +1+0+2(+0)
            - F2 U R2 L2 D // no good

Hard to find solutions:

Skeleton #17 based on corner solution U F2 L2 D B2 D' B2 D' F2 U R2. L=10, 3 spare moves. HH corners on inverse.

- **D (L2 U' L2 U)**
    - After (B2), 1qt edges will be FH (bad) and RH (good): +0+0+0(+3)
        - **(B2 U L2 U' R2 B2 R2 B2) // 13**

Optimal is 12. Found 12 on skeleton #2.

### 2c3, scramble 8

`R' U' F U' D2 F' L B2 U2 R2 F U' F L2 F' L2 B' L2 U2 D2 B D2 R' U' F`

2c3 2e, goal 13.

Skeleton #1 based on corner solution L2 U B2 U' R2 U F2. L=7, 6 spare moves. FD corners on normal, RD corners on inverse.

- L2 U
    - After R2 B2, 1qt edges will be FH (bad) and RH (good): +0+1+2(+3)
        - R2 B2 U' F2 U2 B2 U' // no good
- **(B2 D)**
    - After (L2 U2 L2 B2 L2 B2), 1qt edges will be RD (good) and FD (good): +0+5+0(+1)
        - **(L2 U2 L2 B2 L2 B2 U F2 U R2 B2) // 13**
- 7 more near-miss HTRs
    - (B2 D')
        - After (F2 R2), 1qt edges will be RV (bad) and FV (bad), fr=1: +0+1+0(+5)
            - (F2 R2 U' B2 U') // no good
    - (B2 D)
        - After (B2 L2 U2 B2), 1qt edges will be RD (good) and FV (bad): +0+3+0(+3)
            - (B2 L2 U2 B2 U F2 U') // no good
    - (L2 B2 D')
        - After (F2 R2 L2 U2 F2), 1qt edges will be RD (good) and FH (good): +1+4+0(+0)
            - (F2 R2 L2 U2 F2 U B2 U) // no good
    - (L2 B2 D)
        - After (B2 R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+2(+0)
            - (B2 R2 L2 U B2 U2 F2 U') // no good
    - B2 R2 D
        - After R2 F2 B2 U2 L2, 1qt edges will be FD (good) and RH (good): +1+4+0(+0)
            - R2 F2 B2 U2 L2 U' L2 U' // no good
    - L2 U'
        - After L2 F2 U2 R2, 1qt edges will be FD (good) and RH (good): +0+3+2(+0)
            - L2 F2 U2 R2 U' R2 L2 B2 D' // no good
    - R2 U'
        - After F2 L2 U2 F2, 1qt edges will be FD (good) and RH (good): +0+3+1(+0)
            - F2 L2 U2 F2 U' R2 F2 U' // no good

Skeleton #2 based on corner solution U2 R2 U' B2 U L2 U R2 U2 F2. L=10, 3 spare moves. DD corners on normal, RV corners on inverse.

- U2 F2 L2 D
    - After F2 L2, 1qt edges will be FV (good) and RD (good): +1+1+0(+0)
        - F2 L2 U B2 U' // no good
- 7 more near-miss HTRs
    - (B2 R2 U2 L2 D)
        - After (B2), 1qt edges will be RV (good) and FH (good), fr=1: +1+0+0(+1)
            - (B2 U' L2 U') // no good
    - (B2 U2 L2 D')
        - After (F2 U2 F2 B2), 1qt edges will be RV (good) and FH (good): +0+3+0(+0)
            - (F2 U2 F2 B2 U R2 U') // no good
    - (B2 U2 L2 D)
        - After (F2 B2 U2 F2), 1qt edges will be RV (good) and FH (good): +0+3+0(+0)
            - (F2 B2 U2 F2 U' L2 U') // no good
    - (L2 U2 R2 F2 U)
        - After (B2), 1qt edges will be RV (good) and FV (good), fr=1: +1+0+0(+2)
            - (B2 U' B2 U') // no good
    - (R2 B2 U2 F2 U)
        - After (R2 B2), 1qt edges will be RV (good) and FV (good): +1+1+0(+1)
            - (R2 B2 U' R2 U) // no good
    - (R2 U2 F2 U')
        - After (L2 F2), 1qt edges will be RH (bad) and FV (good), fr=1: +0+1+0(+2)
            - (L2 F2 U' L2 U) // no good
    - (R2 U2 R2 F2 U)
        - After (R2), 1qt edges will be RD (bad) and FH (good), fr=1: +1+0+0(+2)
            - (R2 U' R2 U) // no good

Skeleton #3 based on corner solution B2 U2 R2 U R2 U' F2 U F2 R2 U2. L=10, 3 spare moves. FV corners on normal, DD corners on inverse.

- R2 U2 B2 U
    - After L2 B2, 1qt edges will be FV (good) and RH (good): +0+1+1(+0)
        - L2 B2 U' R2 B2 U // no good
- **B2 U2 R2 U**
    - After R2, 1qt edges will be FV (good) and RH (good): +0+0+3(+0)
        - **R2 U R2 F2 U2 L2 D F2 D2 // 13**
- **B2 U2 R2 U'**
    - After L2 U2 R2, 1qt edges will be FV (good) and RH (good): +0+2+1(+0)
        - **L2 U2 R2 U R2 F2 D' B2 U2 // 13**
- **B2 L2 U2 R2 U'**
    - After L2, 1qt edges will be FV (good) and RH (good): +1+0+1(+0)
        - **L2 U' R2 F2 D' B2 U2 // 12**
- **(U2 B2 D)**
    - After (F2 R2), 1qt edges will be FD (good) and RV (good): +0+1+0(+0)
        - **(F2 R2 U L2 U R2 U2 L2 B2) // 12**
    - After (F2 R2), 1qt edges will be FD (good) and RV (good): +0+1+2(+0)
        - **(F2 R2 U' R2 U2 L2 U R2 U2 B2) // 13**
- **(U2 B2 D')**
    - After (R2 U2 B2 L2), 1qt edges will be FD (good) and RV (good): +0+3+0(+0)
        - **(R2 U2 B2 L2 U' L2 U' L2 D2 B2) // 13**
- 18 more near-miss HTRs
    - (F2 U2 B2 D')
        - After (F2 L2), 1qt edges will be FV (good) and RV (good): +1+1+0(+1)
            - (F2 L2 U B2 U') // no good
    - (U2 B2 D)
        - After (F2 R2), 1qt edges will be FD (good) and RV (good): +0+1+2(+0)
            - (F2 R2 U' L2 U2 L2 U') // no good
    - (U2 F2 U)
        - After (F2 R2), 1qt edges will be FV (good) and RD (good): +0+1+1(+0)
            - (F2 R2 U B2 L2 D) // no good
    - (U2 L2 B2 D')
        - After (R2 F2), 1qt edges will be FV (good) and RD (good): +1+1+0(+0)
            - (R2 F2 U' B2 U) // no good
    - B2 L2 U2 R2 U'
        - After L2, 1qt edges will be FV (good) and RH (good): +1+0+1(+0)
            - L2 U' L2 B2 U // no good
    - B2 U2 B2 R2 U'
        - After L2 B2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - L2 B2 U' B2 U' // no good
    - B2 U2 F2 L2 D'
        - After F2, 1qt edges will be FD (bad) and RV (good), fr=1: +1+0+0(+2)
            - F2 U L2 U // no good
    - B2 U2 L2 D
        - After B2 L2, 1qt edges will be FV (good) and RH (good), fr=1: +0+1+0(+1)
            - B2 L2 U R2 U' // no good
    - B2 U2 L2 D'
        - After L2 U2 F2 R2, 1qt edges will be FV (good) and RH (good): +0+3+0(+0)
            - L2 U2 F2 R2 U' R2 U' // no good
    - B2 U2 R2 U
        - After R2, 1qt edges will be FV (good) and RH (good): +0+0+3(+0)
            - R2 U L2 B2 U2 R2 U' // no good
    - B2 U2 R2 U'
        - After L2 U2 R2, 1qt edges will be FV (good) and RH (good): +0+2+1(+0)
            - L2 U2 R2 U L2 B2 U // no good
    - F2 R2 U2 R2 U'
        - After F2, 1qt edges will be FV (good) and RV (good): +1+0+0(+1)
            - F2 U' F2 U // no good
    - F2 U2 F2 L2 D'
        - After R2, 1qt edges will be FH (bad) and RH (good), fr=1: +1+0+0(+2)
            - R2 U F2 U' // no good
    - F2 U2 R2 U'
        - After F2 U2 F2, 1qt edges will be FV (good) and RV (good): +0+2+0(+1)
            - F2 U2 F2 U F2 U // no good
    - L2 B2 U2 B2 U'
        - After R2, 1qt edges will be FH (bad) and RV (good), fr=1: +1+0+0(+2)
            - R2 U R2 U' // no good
    - L2 U2 F2 U
        - After R2 F2, 1qt edges will be FV (good) and RH (good): +0+1+1(+0)
            - R2 F2 U' B2 L2 D // no good
    - R2 U2 L2 F2 D'
        - After B2 L2, 1qt edges will be FV (good) and RH (good): +1+1+0(+0)
            - B2 L2 U R2 U' // no good
    - U2 L2 U2 B2 D'
        - After F2 R2, 1qt edges will be FV (good) and RH (good), fr=1: +1+1+0(+1)
            - F2 R2 U L2 U' // no good

Skeleton #4 based on corner solution B2 L2 D' R2 D U' L2 U' R2 U B2. L=10, 3 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution R2 F2 U D' R2 D F2 D' F2 D R2. L=10, 3 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U D' B2 D B2 D' B2 D L2. L=9, 4 spare moves. HH corners on inverse.

- No variants with lower bound small enough and a move left after HTR.

Skeleton #7 based on corner solution L2 U' F2 U' D' R2 D R2 D B2. L=10, 3 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution L2 U B2 U' B2 U D' F2 D' F2 L2. L=10, 3 spare moves. FD corners on normal.

- No variants with lower bound small enough.

Optimal is 12. Found 12 on skeleton #3.

### 2c3, scramble 9

`R' U' F R F R' B' L2 F' R2 D' R' U2 F2 U2 L2 D' B2 R2 U2 L2 R' B2 R' U' F`

2c3 6e, goal 13.

Skeleton #1 based on corner solution U R2 U' R2 F2 U. L=5, 8 spare moves. HH corners on normal, HH corners on inverse.

- (U')
    - After R2 F2 R2 F2 B2, 1qt edges will be RD (good) and FD (good): +5+2(+1)
        - R2 F2 R2 F2 B2 U L2 U2 R2 U' // no good
- 5 more near-miss HTRs
    - (U')
        - After (R2), 1qt edges will be RH (good) and FV (bad), fr=1: +0+0+2(+5)
            - (R2 U' F2 R2 L2 D) // no good
    - (U)
        - After (F2 R2 U2 R2 B2 L2 F2 R2), 1qt edges will be RH (good) and FH (good): +0+7+0(+0)
            - (F2 R2 U2 R2 B2 L2 F2 R2 U' L2 U) // no good
    - U
        - After R2 U2 F2 L2 B2, 1qt edges will be RH (good) and FH (good): +0+4+3(+0)
            - R2 U2 F2 L2 B2 U R2 F2 U2 R2 D // no good
    - U
        - After (F2 L2 B2), 1qt edges will be RD (good) and FH (good): +3+3(+0)
            - (F2 L2 B2 U' F2 L2 U2 B2 U) // no good
    - U'
        - After R2 U2 R2 B2 L2 F2, 1qt edges will be RH (good) and FH (good): +0+5+1(+0)
            - R2 U2 R2 B2 L2 F2 U' R2 B2 D' // no good

Skeleton #2 based on corner solution U2 F2 D B2 U B2 D R2 B2. L=8, 5 spare moves. RD corners on normal, FV corners on inverse.

- U2 B2 U
    - After R2 B2, 1qt edges will be RD (good) and FH (good): +0+1+4(+0)
        - R2 B2 U R2 B2 U2 F2 R2 D' // no good
- 5 more near-miss HTRs
    - (B2 R2 U')
        - After (R2), 1qt edges will be FD (bad) and RH (good), fr=1: +1+0+2(+2)
            - (R2 U' F2 R2 L2 D') // no good
    - (L2 U')
        - After (F2 R2 U2 R2 B2), 1qt edges will be FV (good) and RH (good): +0+4+1(+0)
            - (F2 R2 U2 R2 B2 U' B2 R2 D) // no good
    - (L2 U)
        - After (F2 R2 F2 B2), 1qt edges will be FV (good) and RH (good), fr=1: +0+3+1(+1)
            - (F2 R2 F2 B2 U' R2 F2 D') // no good
    - (R2 U)
        - After (B2), 1qt edges will be FH (bad) and RV (good), fr=1: +0+0+3(+2)
            - (B2 U L2 U2 F2 B2 D') // no good
    - U2 F2 D'
        - After B2 U2 L2 F2 R2 L2, 1qt edges will be RD (good) and FH (good): +0+5+0(+0)
            - B2 U2 L2 F2 R2 L2 U B2 U' // no good

Skeleton #3 based on corner solution U2 R2 U B2 D F2 D F2 L2. L=8, 5 spare moves. FD corners on normal, RV corners on inverse.

- U2 R2 U
    - After R2 F2, 1qt edges will be FD (good) and RH (good): +0+1+4(+0)
        - R2 F2 U F2 L2 U2 L2 B2 U' // no good
- 7 more near-miss HTRs
    - (B2 U')
        - After (R2 L2 F2 U2 R2 F2), 1qt edges will be RV (good) and FH (good): +0+5+0(+0)
            - (R2 L2 F2 U2 R2 F2 U B2 U) // no good
    - (B2 U)
        - After (B2), 1qt edges will be RD (bad) and FH (good), fr=1: +0+0+2(+2)
            - (B2 U L2 F2 B2 D) // no good
    - (F2 U)
        - After (R2), 1qt edges will be RD (bad) and FV (good), fr=1: +0+0+3(+2)
            - (R2 U L2 F2 L2 B2 U) // no good
    - (L2 B2 U')
        - After (L2), 1qt edges will be RV (good) and FH (good): +1+0+3(+0)
            - (L2 U R2 B2 U2 R2 U') // no good
    - (L2 F2 D')
        - After (F2 B2 L2), 1qt edges will be RV (good) and FD (bad), fr=1: +1+2+0(+2)
            - (F2 B2 L2 U' B2 U') // no good
    - (R2 F2 U')
        - After (L2 B2), 1qt edges will be RH (bad) and FV (good), fr=1: +1+1+1(+2)
            - (L2 B2 U R2 F2 U') // no good
    - U2 L2 U'
        - After R2 U2 B2 R2 F2 B2, 1qt edges will be FD (good) and RH (good): +0+5+0(+0)
            - R2 U2 B2 R2 F2 B2 U B2 U' // no good

Skeleton #4 based on corner solution U F2 U D' F2 U F2 D. L=8, 5 spare moves. HH corners on normal, HH corners on inverse.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution U' L2 U D B2 U F2 L2 D. L=8, 5 spare moves. HH corners on normal, HH corners on inverse.

- No variants with lower bound small enough and a move left after HTR.

Skeleton #6 based on corner solution U2 L2 B2 D U' B2 D L2 D F2 U. L=10, 3 spare moves. FV corners on inverse.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution F2 R2 D U' R2 D' B2 D L2 U. L=9, 4 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution L2 B2 U D' B2 D' F2 D R2 U. L=9, 4 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Hard to find solutions:

Skeleton #24 based on corner solution L2 U' R2 D' L2 U' F2 U F2 L2 D'. L=10, 3 spare moves. HH corners on normal, RD corners on inverse.

- **(U) L2 D' F2 D'**
    - After B2, 1qt edges will be RD (good) and FH (good): +0+0+3(+0)
        - **B2 U' L2 F2 R2 B2 D' L2 // 13**
- **(U L2 U F2 U')**
    - After (R2 B2), 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
        - **(R2 B2 U B2 L2 D' R2 B2) // 13**

Optimal is 13. Found none. Findable but hard 13 on skeleton #24.

### 2c3, scramble 10

`R' U' F U' L2 B2 L D R B' R2 D' L B' R2 U2 F' B R2 F' D2 L2 D2 R' U' F`

2c3 2e, goal 13.

Skeleton #1 based on corner solution R2 U R2 U' R2 U' F2 U2 R2. L=9, 4 spare moves. DD corners on normal, RD corners on inverse.

- L2 U
    - After F2 R2 L2, 1qt edges will be FD (good) and RV (good): +0+2+1(+0)
        - F2 R2 L2 U' L2 F2 U // no good
- 15 more near-miss HTRs
    - (B2 U2 L2 U')
        - After (F2 B2 U2 B2 L2), 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - (F2 B2 U2 B2 L2 U F2 U) // no good
    - (B2 U2 L2 U)
        - After (B2 R2 F2 B2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (B2 R2 F2 B2 U R2 U) // no good
    - (B2 U2 R2 U)
        - After (B2 R2 L2), 1qt edges will be RD (good) and FD (good): +0+2+1(+1)
            - (B2 R2 L2 U' F2 L2 D') // no good
    - (F2 U2 B2 L2 U')
        - After (L2 F2 B2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (L2 F2 B2 U F2 U) // no good
    - (F2 U2 L2 U)
        - After (L2 F2 R2 L2), 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
            - (L2 F2 R2 L2 U F2 L2 D) // no good
    - (F2 U2 R2 D')
        - After (R2 L2 U2 R2 B2), 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - (R2 L2 U2 R2 B2 U R2 U) // no good
    - (F2 U2 R2 D)
        - After (F2), 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - (F2 U' R2 U) // no good
    - (L2 U2 L2 B2 U)
        - After (R2 U2 R2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (R2 U2 R2 U R2 U) // no good
    - (U2 L2 U2 F2 U')
        - After (R2 F2), 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - (R2 F2 U R2 B2 U) // no good
    - (U2 R2 U2 F2 D')
        - After (B2), 1qt edges will be RV (bad) and FH (good): +1+0+0(+3)
            - (B2 U' L2 U) // no good
    - B2 L2 D
        - After B2 U2 B2, 1qt edges will be FV (good) and RD (good): +1+2+0(+0)
            - B2 U2 B2 U' R2 U // no good
    - B2 L2 D'
        - After F2, 1qt edges will be FV (good) and RD (good): +1+0+2(+0)
            - F2 U F2 B2 R2 D // no good
    - B2 R2 U'
        - After L2 F2, 1qt edges will be FV (good) and RV (good): +1+1+1(+1)
            - L2 F2 U' R2 F2 D' // no good
    - L2 U'
        - After R2 F2 U2 L2, 1qt edges will be FD (good) and RV (good): +0+3+1(+0)
            - R2 F2 U2 L2 U' F2 R2 U // no good
    - R2 U
        - After B2 L2, 1qt edges will be FH (bad) and RV (good): +0+1+0(+3)
            - B2 L2 U L2 U' // no good

Skeleton #2 based on corner solution R2 U2 F2 U B2 U B2 U' R2. L=9, 4 spare moves. RD corners on normal, DD corners on inverse.

- B2 U2 L2 U
    - After L2, 1qt edges will be RH (bad) and FD (good): +0+0+1(+3)
        - L2 U' F2 R2 D // no good
- 15 more near-miss HTRs
    - (F2 L2 D')
        - After (B2 L2), 1qt edges will be FD (good) and RV (good): +1+1+0(+0)
            - (B2 L2 U' F2 U) // no good
    - (F2 R2 U')
        - After (F2 L2), 1qt edges will be FD (good) and RV (good): +1+1+1(+0)
            - (F2 L2 U' F2 R2 D) // no good
    - (L2 D)
        - After (F2 U2 L2 F2 R2), 1qt edges will be FV (good) and RD (good): +0+4+0(+0)
            - (F2 U2 L2 F2 R2 U' B2 U) // no good
    - B2 U2 B2 L2 U'
        - After R2 B2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - R2 B2 U' R2 U // no good
    - B2 U2 B2 R2 U'
        - After B2 R2, 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - B2 R2 U' B2 R2 U // no good
    - B2 U2 R2 D
        - After L2 F2 B2, 1qt edges will be RD (good) and FH (good): +0+2+2(+0)
            - L2 F2 B2 U' F2 B2 L2 D // no good
    - F2 U2 F2 L2 U'
        - After B2 R2, 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - B2 R2 U' F2 R2 U // no good
    - F2 U2 F2 R2 D'
        - After F2 R2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - F2 R2 U' B2 U // no good
    - F2 U2 L2 U
        - After R2 B2 L2 F2 R2, 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - R2 B2 L2 F2 R2 U' B2 U // no good
    - F2 U2 L2 U'
        - After F2 R2 F2 U2 R2, 1qt edges will be RD (good) and FH (good): +0+4+0(+0)
            - F2 R2 F2 U2 R2 U R2 U // no good
    - F2 U2 R2 U
        - After F2 R2, 1qt edges will be RD (good) and FD (good): +0+1+1(+1)
            - F2 R2 U B2 L2 D' // no good
    - U2 L2 U2 B2 U'
        - After F2 R2, 1qt edges will be RD (good) and FD (good): +1+1+1(+1)
            - F2 R2 U F2 L2 D' // no good
    - U2 L2 U2 F2 U'
        - After R2 F2, 1qt edges will be RD (good) and FD (good): +1+1+0(+1)
            - R2 F2 U R2 U' // no good
    - U2 R2 U2 B2 D'
        - After R2 F2 B2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - R2 F2 B2 U' L2 U // no good
    - U2 R2 U2 F2 U'
        - After F2 R2, 1qt edges will be RD (good) and FD (good): +1+1+1(+1)
            - F2 R2 U B2 L2 D' // no good

Skeleton #3 based on corner solution U2 R2 U' R2 U R2 U' R2 F2 U2. L=9, 4 spare moves. RV corners on normal, RV corners on inverse.

- U2 L2 U'
    - After B2 U2 F2 B2, 1qt edges will be RV (good) and FH (good), fr=1: +0+3+0(+1)
        - B2 U2 F2 B2 U' B2 U // no good
- 5 more near-miss HTRs
    - (U2 B2 L2 U')
        - After (B2 U2 B2), 1qt edges will be RV (good) and FV (good): +1+2+0(+1)
            - (B2 U2 B2 U B2 U) // no good
    - L2 U2 L2 U
        - After F2, 1qt edges will be RV (good) and FH (good): +1+0+2(+0)
            - F2 U R2 L2 B2 D' // no good
    - L2 U2 L2 U'
        - After B2 U2 F2, 1qt edges will be RV (good) and FH (good), fr=1: +1+2+0(+1)
            - B2 U2 F2 U' B2 U // no good
    - U2 B2 R2 U
        - After B2, 1qt edges will be RH (bad) and FV (good), fr=1: +1+0+1(+2)
            - B2 U' R2 B2 U' // no good
    - U2 L2 U
        - After F2 U2 F2, 1qt edges will be RV (good) and FH (good): +0+2+2(+0)
            - F2 U2 F2 U' R2 L2 B2 D' // no good

Skeleton #4 based on corner solution R2 U R2 U' R2 U' F2 U D B2. L=10, 3 spare moves. RD corners on normal.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution R2 U R2 U' R2 U' B2 U D B2. L=10, 3 spare moves. FD corners on normal.

- L2 U F2 U' R2 D
    - After F2, 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
        - F2 U' F2 L2 F2 U' // no good

Skeleton #6 based on corner solution R2 U' D' L2 D B2 D R2 D' B2. L=10, 3 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution R2 U' D' L2 D B2 D R2 D' B2. L=10, 3 spare moves. FD corners on inverse.

- (L2 D F2 D' R2 D)
    - After (B2), 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
        - (B2 U B2 R2 B2 U) // no good
- 1 more near-miss HTR
    - (L2 D L2 F2 D F2 U')
        - After (L2), 1qt edges will be FD (good) and RH (good): +1+0+2(+0)
            - (L2 U F2 B2 D') // no good

Skeleton #8 based on corner solution U' R2 U R2 U R2 U' R2 U R2 F2 U2. L=11, 2 spare moves. RV corners on normal, HH corners on inverse.

- U' R2 U B2 L2 D'
    - After L2 F2, 1qt edges will be RV (good) and FH (good): +1+1+0(+0)
        - L2 F2 U' F2 U // no good
- On inverse, linearly: no variants with lower bound small enough.
- 2 more near-miss HTRs
    - U' (U2 F2 R2 U' R2 U)
        - After (F2), 1qt edges will be RD (good) and FH (good): +1+0+1(+0)
            - (F2 U' R2 F2 U) // no good
    - U' R2 U F2 L2 D'
        - After R2 B2, 1qt edges will be RV (good) and FH (good): +1+1+0(+0)
            - R2 B2 U' B2 U // no good

Optimal is 14. Found none.

## 0c0

### 0c0, scramble 1

`R' U' F R2 B' D' R U2 D2 L2 F2 R' B U B2 U B2 D' F2 R2 U' F2 D R' U' F`

0c0 2e, goal 12.

Skeleton #1 based on corner solution U D B2 U2 R2. L=5, 7 spare moves. DD corners on normal, HH corners on inverse.

- With no setup, 1qt edges will be FH (bad) and RD (good): +0+3(+3)
    - **U F2 R2 F2 U R2 U2 B2 L2 B2 L2 D2 // 12**
    - U F2 L2 B2 D // no good
    - **U B2 R2 B2 U R2 U2 B2 R2 B2 R2 D2 // 12**
- 1 more near-miss HTR
    - After (R2 F2 U2 F2), 1qt edges will be RH (good) and FD (bad): +1+3(+3)
        - (R2 F2 U2 F2 U R2 F2 R2 U') // no good

Skeleton #2 based on corner solution B2 U2 R2 U D. L=5, 7 spare moves. HH corners on normal, DD corners on inverse.

- After B2 U2 R2, 1qt edges will be RH (good) and FV (bad): +0+3(+3)
    - **B2 U2 R2 U' R2 B2 R2 U' R2 B2 R2 D2 // 12**
    - **B2 U2 R2 U' L2 B2 L2 U' L2 B2 L2 D2 // 12**
- After B2 U2 F2 R2, 1qt edges will be RH (good) and FD (bad): +1+3(+3)
    - B2 U2 F2 R2 U' L2 B2 L2 U // no good
- On inverse: no variants with lower bound small enough.

Skeleton #3 based on corner solution B2 D U B2 U2. L=5, 7 spare moves. RV corners on normal, FD corners on inverse.

- After F2, 1qt edges will be RD (bad) and FV (good): +0+3(+3)
    - **F2 U B2 R2 B2 U' F2 D2 F2 L2 F2 // 11**
    - **F2 U B2 L2 F2 D R2 U2 R2 F2 U2 B2 // 12**
- After R2 B2, 1qt edges will be RV (good) and FV (good): +1+3(+1)
    - R2 B2 U' L2 F2 R2 D // no good
- 1 more near-miss HTR
    - After (U2 F2 L2), 1qt edges will be FD (good) and RD (good): +1+3(+1)
        - (U2 F2 L2 U L2 F2 L2 U') // no good

Skeleton #4 based on corner solution U2 R2 U D R2. L=5, 7 spare moves. FD corners on normal, RV corners on inverse.

- After U2 L2, 1qt edges will be FH (bad) and RH (good): +0+3(+3)
    - **U2 L2 U' F2 R2 F2 U R2 B2 L2 B2 // 11**
    - U2 L2 U' F2 L2 B2 D' // no good
    - **U2 L2 U' B2 R2 B2 U L2 B2 R2 B2 // 11**
- After U2 B2 L2, 1qt edges will be FD (good) and RH (good): +1+3(+0)
    - **U2 B2 L2 U' B2 R2 B2 U L2 R2 B2 // 11**
- After (B2), 1qt edges will be RV (good) and FV (good): +0+3(+1)
    - **(B2 U R2 B2 R2 U' F2 B2 L2 F2 D2) // 11**
- After (F2 R2 L2), 1qt edges will be RV (good) and FV (good): +2+3(+1)
    - **(F2 R2 L2 U' F2 L2 F2 U R2 F2 D2) // 11**
- 1 more near-miss HTR
    - After (R2 B2), 1qt edges will be RH (bad) and FV (good): +1+3(+3)
        - (R2 B2 U R2 B2 R2 U') // no good

Skeleton #5 based on corner solution L2 U D F2 R2. L=4, 8 spare moves. RD corners on normal, RD corners on inverse.

- After L2, 1qt edges will be RV (bad) and FH (good), fr=1: +0+3(+5)
    - L2 U F2 L2 B2 D // no good
- 1 more near-miss HTR
    - After (L2), 1qt edges will be RH (bad) and FH (good), fr=1: +0+3(+5)
        - (L2 U' F2 R2 B2 D') // no good

Skeleton #6 based on corner solution U2 F2 D U R2 B2 U2. L=6, 6 spare moves. FV corners on normal, FV corners on inverse.

- After U2 R2 F2, 1qt edges will be FD (bad) and RH (good), fr=1: +1+3(+2)
    - U2 R2 F2 U R2 F2 R2 U // no good
- 1 more near-miss HTR
    - After (U2 F2), 1qt edges will be FD (bad) and RV (good), fr=1: +0+3(+2)
        - (U2 F2 U L2 F2 L2 U) // no good

Skeleton #7 based on corner solution B2 D U B2 U D. L=6, 6 spare moves. HH corners on normal.

- (U') B2 U
    - After R2 B2 R2, 1qt edges will be RD (bad) and FH (good): +0+3+0(+3)
        - R2 B2 R2 U' B2 U // no good

Skeleton #8 based on corner solution D' U' B2 D' U' F2. L=6, 6 spare moves. HH corners on inverse.

- U' (B2 U')
    - After (B2 R2 B2), 1qt edges will be RH (good) and FH (good): +0+3+1(+0)
        - (B2 R2 B2 U R2 F2 D') // no good
- 1 more near-miss HTR
    - U' (B2 U)
        - After (R2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+3+1(+0)
            - (R2 B2 R2 U' R2 F2 D') // no good

Optimal is 11. Found 11 on skeleton #3.

### 0c0, scramble 2

`R' U' F U L2 U B2 L U B2 L F L' B2 U2 F2 L' B2 R2 U2 L2 D2 R' U' F`

0c0 2e, goal 12.

Skeleton #1 based on corner solution D U' R2 B2. L=3, 9 spare moves. FD corners on normal, HH corners on inverse.

- After F2 R2 F2, 1qt edges will be FV (bad) and RD (good): +3+3(+3)
    - F2 R2 F2 U' R2 B2 R2 U' // no good
- 1 more near-miss HTR
    - After (B2), 1qt edges will be RV (bad) and FV (bad): +0+3(+6)
        - (B2 U F2 R2 F2 U') // no good

Skeleton #2 based on corner solution F2 L2 D U'. L=3, 9 spare moves. HH corners on normal, RD corners on inverse.

- After F2 R2, 1qt edges will be RD (bad) and FH (good): +1+3(+3)
    - F2 R2 U' R2 F2 L2 D // no good
- 1 more near-miss HTR
    - After (F2 R2 F2), 1qt edges will be RD (good) and FD (good): +3+3(+1)
        - (F2 R2 F2 U' L2 B2 L2 U) // no good

Skeleton #3 based on corner solution F2 D U' B2. L=4, 8 spare moves. RD corners on normal, FD corners on inverse.

- After L2 B2, 1qt edges will be RD (good) and FH (good): +1+3(+0)
    - L2 B2 U B2 R2 B2 U' // no good
- After R2 F2, 1qt edges will be RD (good) and FH (good): +1+3(+0)
    - **R2 F2 U' R2 B2 R2 U R2 L2 U2 L2 // 11**
- After L2 B2, 1qt edges will be RD (good) and FH (good): +1+6(+0)
    - **L2 B2 U F2 L2 F2 U2 F2 B2 D' L2 // 11**
    - **L2 B2 U' F2 B2 U2 B2 L2 B2 D R2 // 11**
- After (R2), 1qt edges will be FD (good) and RD (good): +0+3(+1)
    - **(R2 U' L2 B2 L2 U F2 B2 D2 B2 R2) // 11**
- After (R2), 1qt edges will be FD (good) and RD (good): +0+6(+1)
    - **(R2 U R2 L2 U2 R2 F2 R2 D' B2 L2) // 11**
    - **(R2 U' L2 F2 L2 U2 R2 L2 D F2 R2) // 11**
- After (R2), 1qt edges will be FD (good) and RD (good): +0+7(+1)
    - **(R2 U' L2 U2 R2 L2 U2 F2 R2 D' B2 L2) // 12**
    - **(R2 U' L2 F2 U2 R2 L2 U2 R2 D' B2 L2) // 12**
- 1 more near-miss HTR
    - After (R2), 1qt edges will be FD (good) and RD (good): +0+7(+1)
        - (R2 U R2 F2 R2 U2 R2 B2 R2 U) // no good

Skeleton #4 based on corner solution U2 R2 U D R2 B2 U2. L=6, 6 spare moves. FV corners on normal, RV corners on inverse.

- After U2 R2, 1qt edges will be FV (good) and RH (good), fr=1: +0+3(+1)
    - **U2 R2 U' L2 F2 R2 D' B2 U2 F2 // 10**
- After L2 U2 R2, 1qt edges will be FV (good) and RH (good): +1+3(+0)
    - L2 U2 R2 U' R2 B2 R2 U' // no good
- After R2 U2 R2, 1qt edges will be FV (good) and RH (good): +1+3(+0)
    - **R2 U2 R2 U R2 B2 R2 U F2 R2 L2 U2 // 12**
- After U2 R2, 1qt edges will be FV (good) and RH (good): +0+6(+0)
    - **U2 R2 U' L2 U2 L2 U2 F2 R2 D' B2 U2 // 12**
    - **U2 R2 U' L2 F2 U2 L2 U2 R2 D' B2 U2 // 12**
- After (U2 B2), 1qt edges will be RV (good) and FH (good), fr=1: +0+3(+1)
    - **(U2 B2 U F2 R2 F2 U R2 F2 B2 D2 R2) // 12**
- After (F2 U2 B2), 1qt edges will be RV (good) and FH (good): +1+3(+0)
    - **(F2 U2 B2 U F2 L2 B2 D R2 U2) // 10**
- After (B2 U2 B2), 1qt edges will be RV (good) and FH (good): +1+3(+0)
    - **(B2 U2 B2 U' B2 L2 F2 D' L2 D2 R2 L2) // 12**
- After (U2 B2), 1qt edges will be RV (good) and FH (good): +0+6(+0)
    - **(U2 B2 U F2 U2 B2 U2 L2 B2 D R2 U2) // 12**
    - **(U2 B2 U F2 L2 U2 B2 U2 B2 D R2 U2) // 12**
- 1 more near-miss HTR
    - After (U2 B2), 1qt edges will be RV (good) and FH (good): +0+6(+0)
        - (U2 B2 U B2 U2 B2 U2 R2 B2 U) // no good

Skeleton #5 based on corner solution F2 U2 R2 U D B2 U2. L=7, 5 spare moves. RV corners on normal, DD corners on inverse.

- After F2 U2 R2, 1qt edges will be RH (bad) and FH (good), fr=1: +0+3(+2)
    - F2 U2 R2 U' R2 F2 L2 D' // no good
- On inverse: no variants with lower bound small enough.

Skeleton #6 based on corner solution U2 B2 U D R2 U2 B2. L=7, 5 spare moves. DD corners on normal, FV corners on inverse.

- After U2 B2, 1qt edges will be FD (good) and RV (good): +0+3(+0)
    - **U2 B2 U F2 L2 B2 D R2 U2 F2 // 10**
- After F2 U2 B2, 1qt edges will be FD (good) and RV (good): +1+3(+0)
    - F2 U2 B2 U F2 L2 B2 D' // no good
- After (F2 U2 R2), 1qt edges will be FV (good) and RH (good): +0+3(+0)
    - **(F2 U2 R2 U' L2 F2 R2 D' B2 U2) // 10**
- After (B2 U2 L2), 1qt edges will be FV (good) and RH (good): +0+3(+0)
    - **(B2 U2 L2 U' F2 L2 B2 D' B2 D2 R2 L2) // 12**
- After (U2 R2 U2 F2), 1qt edges will be FV (good) and RH (good): +1+3(+0)
    - **(U2 R2 U2 F2 U L2 F2 R2 D' B2 U2) // 11**
- 1 more near-miss HTR
    - After (F2 R2 U2 R2), 1qt edges will be FV (good) and RH (good), fr=1: +1+3(+1)
        - (F2 R2 U2 R2 U L2 B2 L2 U) // no good

Skeleton #7 based on corner solution D U' R2 F2 U D'. L=5, 7 spare moves. HH corners on normal, HH corners on inverse.

- (D) U
    - After R2 F2 R2 B2 L2 F2, 1qt edges will be RH (good) and FH (good): +0+6+0(+0)
        - R2 F2 R2 B2 L2 F2 U' B2 U' // no good
- 1 more near-miss HTR
    - D (U')
        - After (B2 R2 B2), 1qt edges will be RH (good) and FD (bad): +0+3+0(+3)
            - (B2 R2 B2 U' R2 U) // no good

Skeleton #8 based on corner solution D U' L2 D U' R2. L=6, 6 spare moves. HH corners on inverse.

- **D (L2 U')**
    - After (B2 R2 B2), 1qt edges will be RH (good) and FD (bad): +0+3+0(+3)
        - **(B2 R2 B2 U' R2 U' L2 F2 R2) // 12**
- D (R2 U')
    - After (R2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+3+1(+0)
        - (R2 B2 R2 U' B2 R2 U') // no good
- 2 more near-miss HTRs
    - D (B2 L2 U)
        - After (F2 R2 F2), 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - (F2 R2 F2 U R2 B2 U') // no good
    - D (F2 R2 U')
        - After (L2 B2 L2), 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - (L2 B2 L2 U' R2 B2 U') // no good

Optimal is 10. Found 10 on skeleton #4.

### 0c0, scramble 3

`R' U' F D2 F D' F D' R' U F2 R2 U2 F2 R2 B' L2 D2 R2 D2 B D2 R' U' F`

0c0 2e, goal 12.

Skeleton #1 based on corner solution U' D R2 U2 B2. L=5, 7 spare moves. DD corners on normal, HH corners on inverse.

- With no setup, 1qt edges will be FD (good) and RH (bad): +0+3(+3)
    - U F2 L2 F2 U' // no good
- 1 more near-miss HTR
    - After (F2 U2 L2), 1qt edges will be RV (bad) and FH (good): +0+3(+3)
        - (F2 U2 L2 U' R2 B2 R2 U') // no good

Skeleton #2 based on corner solution L2 U2 R2 F2 U D. L=5, 7 spare moves. HH corners on normal, DD corners on inverse.

- After L2 U2 B2, 1qt edges will be RD (bad) and FH (good): +0+3(+3)
    - L2 U2 B2 U' R2 B2 R2 U // no good
- With no setup on inverse, 1qt edges will be FV (good) and RH (bad): +0+3(+3)
    - **(U L2 F2 R2 D' B2 D2 F2 L2 F2 L2 F2) // 12**
    - **(U R2 F2 L2 D' B2 D2 F2 L2 B2 L2 B2) // 12**
- 1 more near-miss HTR
    - With no setup on inverse, 1qt edges will be FV (good) and RH (bad): +0+3(+3)
        - (U R2 B2 R2 U) // no good

Skeleton #3 based on corner solution L2 U D F2 R2 U2. L=5, 7 spare moves. RV corners on normal, RD corners on inverse.

- After F2 L2, 1qt edges will be RD (bad) and FV (good): +1+3(+3)
    - **F2 L2 U' L2 B2 R2 D F2 D2 B2 L2 B2 // 12**
- After B2 R2, 1qt edges will be RD (bad) and FV (good): +1+3(+3)
    - **B2 R2 U F2 R2 B2 D' B2 D2 B2 R2 F2 // 12**
- After F2 L2, 1qt edges will be RD (bad) and FV (good): +1+3(+3)
    - F2 L2 U' R2 F2 R2 U' // no good
- 1 more near-miss HTR
    - After (U2 F2 L2), 1qt edges will be RV (bad) and FD (good): +1+3(+3)
        - (U2 F2 L2 U' R2 F2 L2 D) // no good

Skeleton #4 based on corner solution F2 D U B2. L=4, 8 spare moves. RD corners on normal, FD corners on inverse.

- After B2, 1qt edges will be RH (bad) and FV (bad), fr=1: +0+3(+5)
    - B2 U F2 R2 B2 D' // no good
- After (R2), 1qt edges will be FV (bad) and RD (good), fr=1: +0+3(+5)
    - **(R2 U R2 B2 R2 U L2 U2 B2 L2 U2) // 11**
- 1 more near-miss HTR
    - After (R2), 1qt edges will be FV (bad) and RD (good), fr=1: +0+3(+5)
        - (R2 U R2 F2 L2 D') // no good

Skeleton #5 based on corner solution U2 F2 U D R2 B2. L=5, 7 spare moves. FD corners on normal, FV corners on inverse.

- After U2 F2, 1qt edges will be FH (bad) and RH (good): +0+3(+3)
    - U2 F2 U' F2 L2 F2 U // no good
- 1 more near-miss HTR
    - After (F2), 1qt edges will be FH (bad) and RH (good): +0+3(+3)
        - (F2 U R2 B2 R2 U) // no good

Skeleton #6 based on corner solution U2 L2 U D R2 U2. L=6, 6 spare moves. FV corners on normal, RV corners on inverse.

- After U2 R2, 1qt edges will be FD (bad) and RV (good), fr=1: +0+3(+2)
    - U2 R2 U' F2 L2 F2 U' // no good
- 1 more near-miss HTR
    - After (U2 L2 F2), 1qt edges will be RV (good) and FD (bad), fr=1: +1+3(+2)
        - (U2 L2 F2 U' R2 B2 R2 U) // no good

Skeleton #7 based on corner solution L2 U D F2 R2 D U. L=6, 6 spare moves. HH corners on normal.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution D U' R2 D' U' R2. L=6, 6 spare moves. HH corners on inverse.

- No variants with lower bound small enough and a move left after HTR.

Optimal is 11. Found 11 on skeleton #4.

### 0c0, scramble 4

`R' U' F D2 F2 U F2 D F' R' D2 L2 F2 B2 U F2 D' F2 D' L2 F R U' R' U' F`

0c0 2e, goal 12.

Skeleton #1 based on corner solution D U' R2 F2 R2. L=2, 10 spare moves. HH corners on normal, HH corners on inverse.

- After F2 B2, 1qt edges will be RH (good) and FD (bad), fr=1: +2+3(+5)
    - F2 B2 U F2 R2 F2 U' // no good
- 1 more near-miss HTR
    - After (F2 B2), 1qt edges will be RH (good) and FV (bad), fr=1: +2+3(+5)
        - (F2 B2 U B2 R2 B2 U') // no good

Skeleton #2 based on corner solution B2 U D' F2 L2. L=4, 8 spare moves. RD corners on normal, FD corners on inverse.

- After B2, 1qt edges will be RH (bad) and FV (bad), fr=1: +0+3(+5)
    - B2 U F2 R2 F2 U' // no good
- 1 more near-miss HTR
    - After (R2), 1qt edges will be FV (bad) and RV (bad), fr=1: +0+3(+5)
        - (R2 U' R2 F2 L2 D) // no good

Skeleton #3 based on corner solution R2 U D' R2 F2. L=4, 8 spare moves. FD corners on normal, RD corners on inverse.

- After R2, 1qt edges will be FD (good) and RV (bad), fr=1: +0+3(+5)
    - R2 U' R2 B2 R2 U // no good
- 1 more near-miss HTR
    - After (B2), 1qt edges will be RH (bad) and FH (good), fr=1: +0+3(+5)
        - (B2 U B2 R2 B2 U') // no good

Skeleton #4 based on corner solution U2 F2 D U' F2 R2 U2. L=6, 6 spare moves. RV corners on normal, FV corners on inverse.

- After U2 B2, 1qt edges will be RH (bad) and FH (good), fr=1: +0+3(+2)
    - U2 B2 U B2 R2 B2 U // no good
- 1 more near-miss HTR
    - After (U2 R2), 1qt edges will be FV (good) and RD (bad), fr=1: +0+3(+2)
        - (U2 R2 U' R2 B2 R2 U') // no good

Skeleton #5 based on corner solution U2 R2 U D' R2 F2 U2. L=6, 6 spare moves. FV corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution R2 U2 F2 U D R2 U2 B2. L=8, 4 spare moves. DD corners on normal, DD corners on inverse.

- After F2 U2 R2, 1qt edges will be FV (good) and RD (good): +0+3(+0)
    - **F2 U2 R2 U' L2 F2 R2 D F2 D2 B2 L2 // 12**
    - F2 U2 R2 U' L2 B2 L2 U' // no good
- After B2 U2 L2, 1qt edges will be FV (good) and RD (good): +0+3(+0)
    - **B2 U2 L2 U' F2 L2 B2 D B2 D2 B2 R2 // 12**
- 1 more near-miss HTR
    - After (R2 U2 F2), 1qt edges will be FD (good) and RV (good): +0+3(+0)
        - (R2 U2 F2 U L2 F2 R2 D) // no good

Skeleton #7 based on corner solution B2 U D' F2 L2 U D'. L=6, 6 spare moves. HH corners on normal.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution D U' L2 F2 U D' F2. L=6, 6 spare moves. HH corners on inverse.

- D (F2 D')
    - After (R2 L2), 1qt edges will be RH (good) and FH (good): +0+2+2(+0)
        - (R2 L2 U' F2 U2 F2 U) // no good
- 1 more near-miss HTR
    - D (F2 D)
        - After (R2 U2 R2 U2 L2), 1qt edges will be RH (good) and FH (good): +0+5+0(+0)
            - (R2 U2 R2 U2 L2 U B2 U') // no good

Optimal is 12. Found 12 on skeleton #6.

### 0c0, scramble 5

`R' U' F U' L U' F' B D2 B R L F U' B2 R2 U F2 R2 D2 L2 F2 D' R' U' F`

0c0 6e, goal 12.

Skeleton #1 based on corner solution U D R2. L=3, 9 spare moves. FD corners on normal, HH corners on inverse.

- No variants with lower bound small enough.

Skeleton #2 based on corner solution B2 U D R2 U2. L=5, 7 spare moves. FV corners on normal, FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #3 based on corner solution R2 U' D B2 U2 R2. L=6, 6 spare moves. DD corners on normal, RD corners on inverse.

- After L2, 1qt edges will be FV (good) and RV (good): +0+5(+1)
    - L2 U R2 F2 L2 F2 B2 U' // no good
- 1 more near-miss HTR
    - After (L2 U2 B2), 1qt edges will be RD (good) and FD (good): +0+5(+1)
        - (L2 U2 B2 U L2 B2 R2 F2 B2 U') // no good

Skeleton #4 based on corner solution U2 R2 U D' F2 L2. L=5, 7 spare moves. RD corners on normal, RV corners on inverse.

- On normal: no variants with lower bound small enough.
- After (R2), 1qt edges will be RV (good) and FD (bad), fr=1: +0+5(+2)
    - (R2 U' R2 L2 B2 R2 F2 U) // no good

Skeleton #5 based on corner solution R2 U2 F2 U D B2 U2. L=7, 5 spare moves. RV corners on normal, DD corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U2 F2 D U'. L=4, 8 spare moves. HH corners on normal.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution U D R2 U D'. L=5, 7 spare moves. HH corners on normal, HH corners on inverse.

- (D) U
    - After L2 B2 R2, 1qt edges will be RH (good) and FH (good): +0+3+3(+0)
        - L2 B2 R2 U F2 U2 R2 B2 U // no good
- On inverse, with the premove U': no variants with lower bound small enough.

Skeleton #8 based on corner solution B2 U D L2 U D. L=6, 6 spare moves. HH corners on normal.

- (D') F2 D'
    - After F2 L2 B2, 1qt edges will be RH (good) and FD (bad): +0+3+0(+3)
        - F2 L2 B2 U R2 U // no good
- 3 more near-miss HTRs
    - (D') B2 U
        - After L2 B2 R2, 1qt edges will be RH (good) and FH (good): +0+3+1(+0)
            - L2 B2 R2 U' R2 B2 U // no good
    - (D') L2 B2 U
        - After R2 B2 L2, 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - R2 B2 L2 U' F2 L2 D' // no good
    - (D') R2 F2 U'
        - After B2 L2 F2, 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - B2 L2 F2 U F2 L2 U' // no good

Optimal is 13. Found none.

## 4c3

### 4c3, scramble 1

`R' U' F D R B2 R B2 R' B2 R' U2 B2 R B2 F L' R B U R' U F2 R' U' F`

4c3 6e, goal 13.

Skeleton #1 based on corner solution B2 U2 R2 D F2 U' B2 U2 R2 D. L=10, 3 spare moves. HH corners on normal, DD corners on inverse.

- (D)
    - After R2 U2 R2 B2, 1qt edges will be FV (good) and RD (good): +1+2(+0)
        - R2 U2 R2 B2 U L2 U2 L2 U' // no good
- **(D')**
    - After B2 U2 R2, 1qt edges will be FH (bad) and RV (good): +0+0(+3)
        - **B2 U2 R2 U L2 U L2 D2 B2 R2 B2 R2 // 13**
- **(D')**
    - After (R2 B2 R2 B2 U2 R2), 1qt edges will be FD (good) and RV (good): +0+3+0(+0)
        - **(R2 B2 R2 B2 U2 R2 U' R2 U' L2 D2 B2) // 13**
- 4 more near-miss HTRs
    - (D')
        - After (L2 F2 L2 B2 U2 L2), 1qt edges will be FD (good) and RV (good): +0+3+0(+0)
            - (L2 F2 L2 B2 U2 L2 U' B2 U') // no good
    - (D)
        - After (R2 U2 R2 L2 B2), 1qt edges will be FV (good) and RV (good): +0+2+0(+1)
            - (R2 U2 R2 L2 B2 U' R2 U) // no good
    - F2 U2 B2 R2 U'
        - After L2, 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - L2 U F2 U2 L2 D // no good
    - R2 U2 R2 B2 U'
        - After L2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - L2 U R2 F2 U2 F2 U // no good

Skeleton #2 based on corner solution D' L2 U B2 U2 R2 D R2 U2. L=9, 4 spare moves. RV corners on normal, HH corners on inverse.

- On normal: no variants with lower bound small enough.
- On inverse, with the premove D': no variants with lower bound small enough.
- (U2 R2 D')
    - After (L2 F2 R2 F2 U2 L2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
        - (L2 F2 R2 F2 U2 L2 U R2 U') // no good

Skeleton #3 based on corner solution D' L2 U F2 U' D' F2 U F2 U2. L=10, 3 spare moves. RV corners on normal, HH corners on inverse.

- No variants with lower bound small enough.

Skeleton #4 based on corner solution D' L2 U B2 U D B2 U R2 U2. L=10, 3 spare moves. RV corners on normal, HH corners on inverse.

- On normal: no variants with lower bound small enough.
- D' (U2 L2 D' L2 F2 D)
    - After (R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
        - (R2 L2 U F2 U) // no good

Skeleton #5 based on corner solution D' L2 U' R2 U D L2 U' R2 U2. L=10, 3 spare moves. RV corners on normal, HH corners on inverse.

- D' B2 L2 D L2 D
    - After R2 L2, 1qt edges will be RV (good) and FH (good): +1+2+0(+0)
        - R2 L2 U F2 U // no good
- 1 more near-miss HTR
    - D' (U2 R2 U L2 U)
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +0+2+1(+0)
            - (F2 B2 U F2 R2 D') // no good

Skeleton #6 based on corner solution D' L2 U' L2 U' D' R2 U' F2 U2. L=10, 3 spare moves. RV corners on normal, HH corners on inverse.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution L2 D L2 U' B2 U' R2 U R2 F2 D. L=10, 3 spare moves. HH corners on normal, RD corners on inverse.

- (D') R2 D F2 D'
    - After R2 B2 L2 B2, 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
        - R2 B2 L2 B2 U B2 U // no good
- 5 more near-miss HTRs
    - (D' B2 U B2 R2 U)
        - After (F2 R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (F2 R2 L2 U F2 U) // no good
    - (D') F2 R2 D' L2 U
        - After R2 B2, 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
            - R2 B2 U' L2 B2 D // no good
    - B2 L2 D' B2 U R2 U
        - After R2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - R2 U' F2 L2 D' // no good
    - R2 U F2 L2 D R2 U
        - After R2 B2, 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - R2 B2 U R2 U' // no good
    - R2 U L2 D' F2 U'
        - After B2, 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - B2 U B2 U // no good

Skeleton #8 based on corner solution U2 R2 U' F2 D L2 U B2 U' L2 D. L=11, 2 spare moves. HH corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Optimal is 13. Found 13 on skeleton #1.

### 4c3, scramble 2

`R' U' F R' U2 L2 U' F D' L D2 L U' F R2 L2 U2 R2 B2 U' R2 U2 F2 R' U' F`

4c3 4e, goal 13.

Skeleton #1 based on corner solution U2 B2 D L2 U2 F2 U' L2 D. L=9, 4 spare moves. HH corners on normal, FV corners on inverse.

- **(U')**
    - After U2 B2, 1qt edges will be RH (bad) and FH (good): +0+1(+3)
        - **U2 B2 U B2 U2 F2 L2 D F2 R2 F2 R2 // 13**
    - After F2 U2 B2, 1qt edges will be RH (bad) and FH (good): +1+0(+3)
        - **F2 U2 B2 U B2 U2 L2 D F2 R2 F2 R2 // 13**
        - **F2 U2 B2 U' L2 U2 B2 D' B2 L2 B2 L2 // 13**
    - After R2 B2 U2 F2 R2, 1qt edges will be RD (good) and FH (good): +3+1(+0)
        - **R2 B2 U2 F2 R2 U' R2 U2 R2 B2 U L2 // 13**
    - After R2 B2 U2 B2 L2, 1qt edges will be RD (good) and FH (good): +3+1(+0)
        - R2 B2 U2 B2 L2 U L2 U2 L2 B2 U // no good
    - After L2 F2 U2 F2 R2, 1qt edges will be RD (good) and FH (good): +3+1(+0)
        - **L2 F2 U2 F2 R2 U' L2 U2 L2 F2 U R2 // 13**
    - After F2 U2 B2 L2 F2 L2, 1qt edges will be RD (good) and FH (good): +4+0(+0)
        - **F2 U2 B2 L2 F2 L2 U B2 U2 L2 D R2 // 13**
        - **F2 U2 B2 L2 F2 L2 U' L2 U2 B2 D' L2 // 13**
- **(U')**
    - After (R2), 1qt edges will be FD (bad) and RH (good), fr=1: +0+0+0(+2)
        - **(R2 U L2 U2 F2 D R2 B2 R2 F2 D2 F2) // 13**
        - **(R2 U' F2 U2 L2 D' L2 F2 L2 B2 U2 F2) // 13**
    - After (L2), 1qt edges will be FV (good) and RV (good), fr=1: +0+0+1(+2)
        - **(L2 U' B2 R2 U2 R2 U R2 F2 U2 B2 R2) // 13**
    - After (R2 F2 R2 F2), 1qt edges will be FV (good) and RH (good), fr=1: +0+3+0(+1)
        - **(R2 F2 R2 F2 U L2 U2 F2 D F2 D2 F2) // 13**
        - **(R2 F2 R2 F2 U' F2 U2 L2 D' B2 U2 F2) // 13**
    - After (R2 F2 R2 F2), 1qt edges will be FV (good) and RH (good): +0+3+1(+0)
        - **(R2 F2 R2 F2 U' F2 R2 U2 L2 D' B2 U2) // 13**
- 10 more near-miss HTRs
    - (U')
        - After (R2 F2 R2 F2), 1qt edges will be FV (good) and RH (good): +0+3+1(+0)
            - (R2 F2 R2 F2 U L2 F2 U2 F2 D) // no good
    - (U)
        - After (F2 L2 U2 R2 F2), 1qt edges will be FV (good) and RH (good): +0+4+0(+0)
            - (F2 L2 U2 R2 F2 U R2 U2 F2 D) // no good
    - B2 U2 F2 U
        - After R2 U2 B2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - R2 U2 B2 U F2 R2 D' // no good
    - B2 U2 F2 U'
        - After B2 U2 R2, 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - B2 U2 R2 U' F2 R2 D' // no good
    - U2 F2 U
        - After R2 U2 F2, 1qt edges will be RV (bad) and FH (good): +0+0+1(+3)
            - R2 U2 F2 U' F2 L2 U // no good
    - U2 F2 U'
        - After F2 U2 R2, 1qt edges will be RV (bad) and FH (good): +0+0+1(+3)
            - F2 U2 R2 U F2 L2 U // no good
    - U2 L2 B2 D
        - After L2 U2 R2 F2, 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - L2 U2 R2 F2 U L2 U // no good
    - U2 L2 F2 U'
        - After R2 B2 U2 R2 F2, 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - R2 B2 U2 R2 F2 U B2 U' // no good
    - U2 R2 B2 D
        - After B2 L2 U2 F2 R2, 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - B2 L2 U2 F2 R2 U' F2 U' // no good
    - U2 R2 F2 U'
        - After L2 F2 U2 L2 B2, 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - L2 F2 U2 L2 B2 U F2 U' // no good

Skeleton #2 based on corner solution U' D' L2 U B2 U2 R2 U' F2 U. L=10, 3 spare moves. HH corners on inverse.

- D' (D' F2 D)
    - After (R2 F2 U2 B2), 1qt edges will be RH (good) and FH (good): +0+1+0(+0)
        - (R2 F2 U2 B2 U B2 U') // no good
- On inverse, linearly: no variants with lower bound small enough.
- 3 more near-miss HTRs
    - D' (D' F2 D')
        - After (F2 L2 U2 L2), 1qt edges will be RH (good) and FH (good): +0+1+0(+0)
            - (F2 L2 U2 L2 U' B2 U') // no good
    - D' (D' L2 F2 D')
        - After (B2 L2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (B2 L2 U2 R2 U' R2 U') // no good
    - D' (D' L2 F2 D)
        - After (L2 F2 U2 F2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (L2 F2 U2 F2 U R2 U) // no good

Skeleton #3 based on corner solution U2 B2 D L2 D U R2 U' F2 U. L=10, 3 spare moves. HH corners on normal.

- No variants with lower bound small enough.

Skeleton #4 based on corner solution U2 B2 D' B2 D U B2 U B2 U. L=10, 3 spare moves. HH corners on normal.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution U2 B2 D R2 D' U' R2 U' B2 U. L=10, 3 spare moves. HH corners on normal.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U2 B2 D' B2 D' U' F2 U F2 U. L=10, 3 spare moves. HH corners on normal.

- No variants with lower bound small enough.

Optimal is 13. Found 13 on skeleton #1.

### 4c3, scramble 3

`R' U' F U F' R D F L F' R' U2 L2 D2 B2 U R2 U L2 D2 F' L' F' R' U' F`

4c3 6e, goal 13.

Skeleton #1 based on corner solution R2 U F2 U2 L2 U' B2 U'. L=8, 5 spare moves. HH corners on normal, RD corners on inverse.

- With the premove (D): no variants with lower bound small enough.
- **L2 D**
    - After F2 U2 F2 L2, 1qt edges will be RV (bad) and FH (good): +0+1+0(+3)
        - **F2 U2 F2 L2 U F2 U' F2 L2 F2 D2 // 13**
    - After B2 R2 B2 L2 U2 B2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
        - B2 R2 B2 L2 U2 B2 U L2 U // no good
- **B2 L2 D'**
    - After B2 R2 U2 L2, 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
        - **B2 R2 U2 L2 U' B2 U R2 L2 U2 // 13**
- On inverse: no variants with lower bound small enough.
- 7 more near-miss HTRs
    - B2 L2 D
        - After R2 F2 U2 F2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - R2 F2 U2 F2 U B2 R2 L2 D' // no good
    - B2 L2 D'
        - After R2 U2 R2 B2, 1qt edges will be RH (good) and FV (bad): +1+1+0(+3)
            - R2 U2 R2 B2 U' R2 U // no good
    - B2 R2 U
        - After L2 B2 U2 B2, 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - L2 B2 U2 B2 U F2 L2 U // no good
    - B2 R2 U'
        - After F2 R2 U2 R2, 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - F2 R2 U2 R2 U' F2 R2 D // no good
    - F2 R2 U
        - After B2 R2 U2 R2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - B2 R2 U2 R2 U' R2 U2 L2 U' // no good
    - F2 R2 U'
        - After R2 U2 R2 L2 F2, 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - R2 U2 R2 L2 F2 U B2 U // no good
    - R2 U
        - After L2 B2 U2 B2, 1qt edges will be RD (bad) and FH (good): +0+1+1(+3)
            - L2 B2 U2 B2 U L2 F2 U' // no good

Skeleton #2 based on corner solution R2 U F2 U D F2 D' B2 U'. L=9, 4 spare moves. HH corners on normal, RD corners on inverse.

- (D) B2 L2 D' R2 D
    - After F2 R2 B2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
        - F2 R2 B2 U' L2 U // no good
- 7 more near-miss HTRs
    - (D B2 U B2 U')
        - After (F2 R2 B2), 1qt edges will be RD (good) and FD (good): +0+3+0(+1)
            - (F2 R2 B2 U R2 U') // no good
    - (D B2 U F2 U)
        - After (F2 L2 B2), 1qt edges will be RD (good) and FD (good): +0+3+0(+1)
            - (F2 L2 B2 U' L2 U') // no good
    - (D F2 U L2 U)
        - After (L2 F2 R2), 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
            - (L2 F2 R2 U' R2 B2 D') // no good
    - (D F2 U R2 U)
        - After (B2 R2 F2), 1qt edges will be RD (good) and FD (good): +0+3+0(+1)
            - (B2 R2 F2 U' F2 U') // no good
    - (D L2 B2 U' L2 U')
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (F2 B2 U' B2 R2 D) // no good
    - (D) R2 U L2 F2 D
        - After R2 L2, 1qt edges will be FD (good) and RD (good): +1+2+0(+1)
            - R2 L2 U B2 U' // no good
    - (D) R2 U R2 B2 U'
        - After B2 R2 F2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - B2 R2 F2 U B2 U' // no good

Skeleton #3 based on corner solution R2 U' L2 D U R2 D F2 U'. L=9, 4 spare moves. HH corners on normal, RD corners on inverse.

- (D) L2 U' B2 U
    - After R2 L2, 1qt edges will be FD (good) and RD (good): +0+2+1(+1)
        - R2 L2 U L2 F2 D // no good
- 6 more near-miss HTRs
    - (D B2 U' L2 U')
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +0+2+1(+0)
            - (F2 B2 U' B2 R2 D') // no good
    - (D F2 U' L2 B2 U)
        - After (R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (R2 L2 U R2 U') // no good
    - (D) F2 L2 U L2 U'
        - After F2 L2 B2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - F2 L2 B2 U B2 U' // no good
    - (D) F2 L2 U R2 U
        - After B2 L2 F2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - B2 L2 F2 U' F2 U' // no good
    - (D) R2 U' B2 R2 D'
        - After R2 F2 L2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - R2 F2 L2 U B2 U' // no good
    - (D) R2 U' F2 L2 U
        - After L2 F2 R2, 1qt edges will be FD (good) and RH (good): +1+3+0(+0)
            - L2 F2 R2 U' L2 U' // no good

Skeleton #4 based on corner solution L2 D B2 U' D' B2 U' R2 U'. L=9, 4 spare moves. HH corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution L2 D' L2 U' D' R2 U L2 U'. L=9, 4 spare moves. HH corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution R2 U F2 U' B2 U R2 U B2 U F2. L=11, 2 spare moves. FD corners on normal, RD corners on inverse.

- L2 D F2 U' F2 U
    - After F2 L2, 1qt edges will be FD (good) and RD (good): +0+1+0(+1)
        - F2 L2 U' L2 U // no good
- 3 more near-miss HTRs
    - (R2 F2 U B2 D R2 U)
        - After (L2), 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
            - (L2 U' L2 U') // no good
    - L2 D F2 U' R2 B2 D'
        - After L2 F2, 1qt edges will be FD (good) and RH (good): +1+1+0(+0)
            - L2 F2 U B2 U' // no good
    - L2 D R2 F2 U R2 U'
        - After R2 B2, 1qt edges will be FD (good) and RH (good): +1+1+0(+0)
            - R2 B2 U B2 U' // no good

Skeleton #7 based on corner solution D U' B2 D B2 U2 L2 U' L2 D'. L=10, 3 spare moves. HH corners on inverse.

- D (U F2 R2 U')
    - After (L2 F2 U2 F2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
        - (L2 F2 U2 F2 U' F2 U') // no good
- On inverse, linearly: no variants with lower bound small enough.

Skeleton #8 based on corner solution R2 F2 U D' L2 D F2 U2 R2 U' R2 D'. L=11, 2 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Optimal is 13. Found 13 on skeleton #1.

### 4c3, scramble 4

`R' U' F U R F R' B2 U2 D' F' U R2 U L2 D' L2 D2 B2 R2 U2 B2 R' U' F`

4c3 2e, goal 13.

Skeleton #1 based on corner solution L2 U B2 U2 R2 D' L2 D F2 R2. L=9, 4 spare moves. FD corners on normal, RD corners on inverse.

- R2 D'
    - After L2 B2 L2 B2 U2 R2, 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
        - L2 B2 L2 B2 U2 R2 U' B2 U // no good
- 5 more near-miss HTRs
    - (R2 F2 U')
        - After (F2), 1qt edges will be RH (bad) and FD (good): +1+0+0(+3)
            - (F2 U L2 U2 B2 D) // no good
    - B2 L2 U'
        - After B2 L2 U2 L2, 1qt edges will be FD (good) and RH (good): +1+1+1(+0)
            - B2 L2 U2 L2 U' F2 L2 U // no good
    - B2 R2 D'
        - After F2 L2 U2 R2, 1qt edges will be FD (good) and RH (good): +1+1+0(+0)
            - F2 L2 U2 R2 U' B2 U // no good
    - F2 L2 U
        - After R2 L2 B2 U2 R2, 1qt edges will be FD (good) and RH (good): +1+2+0(+0)
            - R2 L2 B2 U2 R2 U' B2 U // no good
    - F2 L2 U'
        - After R2 U2 F2 R2 L2, 1qt edges will be FD (good) and RH (good): +1+2+0(+0)
            - R2 U2 F2 R2 L2 U R2 U // no good

Skeleton #2 based on corner solution R2 U' L2 U D L2 D R2 D' L2. L=10, 3 spare moves. RD corners on inverse.

- **(B2 U B2 U L2 D)**
    - After (F2 L2 F2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
        - **(F2 L2 F2 U' B2 U R2) // 13**
- (B2 U B2 U R2 D)
    - After (B2 R2 B2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
        - (B2 R2 B2 U' F2 U) // no good
- 3 more near-miss HTRs
    - (B2 U L2 F2 U' L2 U')
        - After (R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (R2 L2 U' L2 U') // no good
    - (B2 U R2 F2 U' R2 U')
        - After (R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (R2 L2 U' R2 U') // no good
    - (L2 F2 U' B2 U' F2 U')
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (F2 B2 U' B2 U') // no good

Skeleton #3 based on corner solution R2 D' F2 D' U' F2 U B2 U' F2. L=10, 3 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #4 based on corner solution R2 U F2 U D B2 D' L2 D' R2. L=10, 3 spare moves. RD corners on inverse.

- (B2 U B2 U' B2 U')
    - After (F2 L2 F2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
        - (F2 L2 F2 U F2 U) // no good
- 1 more near-miss HTR
    - (B2 U B2 U' F2 U')
        - After (B2 R2 B2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (B2 R2 B2 U B2 U) // no good

Skeleton #5 based on corner solution R2 D L2 D' U' R2 U' F2 U' B2. L=10, 3 spare moves. RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution L2 U' R2 D L2 U' R2 U' R2 B2 D. L=10, 3 spare moves. HH corners on normal, RD corners on inverse.

- (D') L2 D' F2 D
    - After B2, 1qt edges will be FD (good) and RD (good): +0+0+0(+1)
        - B2 U' F2 U // no good
- 5 more near-miss HTRs
    - (D' L2 B2 D F2 U)
        - After (R2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (R2 U' R2 F2 B2 D) // no good
    - (D' R2 B2 D B2 D)
        - After (F2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (F2 U' R2 L2 F2 D') // no good
    - (D') L2 D' B2 U
        - After B2, 1qt edges will be FH (bad) and RD (good): +0+0+0(+3)
            - B2 U' R2 U' // no good
    - L2 U' L2 U L2 U'
        - After R2 L2 F2, 1qt edges will be RH (good) and FH (good): +0+2+0(+0)
            - R2 L2 F2 U' R2 U' // no good
    - L2 U' R2 D L2 U'
        - After R2, 1qt edges will be RH (good) and FH (good): +0+0+1(+0)
            - R2 U' R2 B2 D' // no good

Skeleton #7 based on corner solution L2 U R2 D' F2 U L2 D L2 U. L=10, 3 spare moves. HH corners on normal, RD corners on inverse.

- With the premove (D'): no variants with lower bound small enough.
- Linearly: no variants with lower bound small enough and a move left after HTR.
- (D' R2 D' B2 U)
    - After (R2 U2 R2), 1qt edges will be RD (good) and FH (good): +0+2+0(+0)
        - (R2 U2 R2 U' R2 U) // no good

Skeleton #8 based on corner solution L2 U' R2 D F2 U' F2 U' R2 D' R2. L=11, 2 spare moves. RD corners on normal, RD corners on inverse.

- R2 D' B2 R2 U' R2 U
    - After F2, 1qt edges will be RD (good) and FH (good): +1+0+1(+0)
        - F2 U L2 B2 D' // no good
- 3 more near-miss HTRs
    - (F2 L2 U' B2 U' R2 U')
        - After (R2), 1qt edges will be RD (good) and FD (good): +1+0+0(+1)
            - (R2 U R2 U) // no good
    - (L2 U L2 D L2 F2 U')
        - After (L2 F2), 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - (L2 F2 U' B2 U) // no good
    - L2 U' B2 R2 D' L2 D
        - After L2 B2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - L2 B2 U' R2 U // no good

Optimal is 13. Found 13 on skeleton #2.

### 4c3, scramble 5

`R' U' F R2 B2 R' U F2 U' F' U2 L' F2 R' U2 L' D2 F2 R F2 D' B2 D2 R' U' F`

4c3 6e, goal 13.

Skeleton #1 based on corner solution F2 D R2 U B2 U2 L2 D' R2 U2. L=10, 3 spare moves. RV corners on normal, FD corners on inverse.

- B2 U
    - After R2, 1qt edges will be RH (bad) and FH (good), fr=1: +0+0+0(+2)
        - R2 U F2 U2 L2 U' // no good
- 1 more near-miss HTR
    - (U2 L2 D)
        - After (R2 U2 B2 L2 B2 L2), 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
            - (R2 U2 B2 L2 B2 L2 U R2 U) // no good

Skeleton #2 based on corner solution F2 D R2 U B2 U D F2 U' L2 U2. L=11, 2 spare moves. RV corners on normal.

- No variants with lower bound small enough.

Skeleton #3 based on corner solution F2 D R2 U' L2 U D L2 U L2 U2. L=11, 2 spare moves. RV corners on normal.

- No variants with lower bound small enough.

Skeleton #4 based on corner solution F2 D R2 U' R2 U' D' R2 U B2 U2. L=11, 2 spare moves. RV corners on normal.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution F2 D R2 U F2 U' D' B2 U' B2 U2. L=11, 2 spare moves. RV corners on normal.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U' F2 D' L2 U' L2 U B2 D' R2 B2 U2. L=11, 2 spare moves. RV corners on normal, HH corners on inverse.

- U' R2 B2 U B2 D
    - After L2 F2, 1qt edges will be RV (good) and FH (good): +1+1+0(+0)
        - L2 F2 U B2 U' // no good
- On inverse, with the premove U': no variants with lower bound small enough.
- On inverse, linearly: no variants with lower bound small enough and a move left after HTR.

Skeleton #7 based on corner solution U' R2 D' F2 U' L2 D B2 U' R2 U2. L=11, 2 spare moves. RV corners on normal, HH corners on inverse.

- On normal: no variants with lower bound small enough.
- On inverse, with the premove U': no variants with lower bound small enough.
- (R2 U2 L2 D' F2 U' F2 U)
    - After (L2), 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
        - (L2 U F2 U') // no good

Skeleton #8 based on corner solution F2 D R2 U B2 U2 L2 D' R2 U D. L=11, 2 spare moves. HH corners on normal.

- No variants with lower bound small enough.

Optimal is 14. Found none.

## 4b2

### 4b2, scramble 1

`R' U' F U F R2 F2 L' D2 L2 U2 B2 L' D2 U2 L F D L2 D2 F' L2 U2 R' U' F`

4b2 8e, goal 12.

Skeleton #1 based on corner solution U2 B2 U F2 R2 U'. L=5, 7 spare moves. HH corners on normal, FV corners on inverse.

- After U2 F2, 1qt edges will be RH (good) and FD (bad): +0+3(+3)
    - U2 F2 U F2 R2 F2 R2 D' // no good
- With no setup on inverse, 1qt edges will be FV (good) and RV (good): +0+3(+1)
    - **(U L2 F2 R2 B2 U' R2 F2 D2 F2 L2 B2) // 12**
    - **(U L2 F2 L2 F2 D' R2 F2 U2 L2 B2 R2) // 12**
- 1 more near-miss HTR
    - After (F2 B2), 1qt edges will be FV (good) and RV (good): +2+3(+1)
        - (F2 B2 U F2 R2 B2 L2 U') // no good

Skeleton #2 based on corner solution U2 B2 U B2 D U' B2 D'. L=8, 4 spare moves. HH corners on normal, FV corners on inverse.

- U2 B2 U B2 D'
    - After R2 B2 L2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
        - R2 B2 L2 U' B2 U // no good
- 5 more near-miss HTRs
    - (U B2 D')
        - After (F2 R2 B2), 1qt edges will be FV (good) and RH (good): +0+3+0(+0)
            - (F2 R2 B2 U' B2 U) // no good
    - (U F2 D')
        - After (F2 L2 B2), 1qt edges will be FV (good) and RH (good): +0+3+0(+0)
            - (F2 L2 B2 U' F2 U) // no good
    - U2 B2 U F2 D'
        - After R2 F2 L2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - R2 F2 L2 U' F2 U // no good
    - U2 F2 U L2 D'
        - After R2 B2 L2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - R2 B2 L2 U' L2 U // no good
    - U2 F2 U R2 D'
        - After R2 F2 L2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - R2 F2 L2 U' R2 U // no good

Skeleton #3 based on corner solution D U L2 U R2 B2 D'. L=6, 6 spare moves. HH corners on normal, HH corners on inverse.

- (U) U
    - After B2 L2 F2, 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
        - B2 L2 F2 U' R2 B2 D // no good
- On inverse, linearly: no variants with lower bound small enough.
- 2 more near-miss HTRs
    - (U) U'
        - After F2 B2, 1qt edges will be RD (good) and FD (good): +0+2+3(+1)
            - F2 B2 U' B2 R2 F2 B2 D' // no good
    - D' (U)
        - After (F2 R2), 1qt edges will be RH (good) and FH (good): +0+1+4(+0)
            - (F2 R2 U' F2 U2 F2 R2 B2 D) // no good

Skeleton #4 based on corner solution B2 U D L2 U' R2 B2 D'. L=7, 5 spare moves. HH corners on normal, FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution B2 U2 L2 D' U L2 U B2 U'. L=9, 3 spare moves. DD corners on inverse.

- (U L2 D')
    - After (F2), 1qt edges will be FD (good) and RV (good): +0+0+3(+0)
        - (F2 U L2 F2 R2 D) // no good

Skeleton #6 based on corner solution U2 R2 D U' R2 U' B2 U'. L=8, 4 spare moves. RV corners on inverse.

- (U L2 D)
    - After (B2), 1qt edges will be RV (good) and FH (good): +0+0+3(+0)
        - (B2 U' R2 B2 L2 D') // no good

Skeleton #7 based on corner solution U2 B2 U' R2 D U R2 B2 D. L=8, 4 spare moves. HH corners on normal, FV corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution D L2 U' B2 U' L2 D' F2 R2. L=8, 4 spare moves. FD corners on normal, HH corners on inverse.

- D R2 U'
    - After F2 L2, 1qt edges will be FV (bad) and RD (good): +0+1+0(+3)
        - F2 L2 U R2 U' // no good
- 10 more near-miss HTRs
    - (B2 D' L2 U')
        - After (B2 R2), 1qt edges will be RD (bad) and FH (good): +0+1+0(+3)
            - (B2 R2 U L2 U') // no good
    - (B2 D' R2 U')
        - After (B2 U2 F2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (B2 U2 F2 B2 U R2 U) // no good
    - (B2 D' R2 U)
        - After (F2 B2 U2 F2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 B2 U2 F2 U' R2 U) // no good
    - (F2 U' L2 D')
        - After (B2 U2 F2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (B2 U2 F2 B2 U F2 U) // no good
    - (F2 U' L2 D)
        - After (F2 B2 U2 B2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 B2 U2 B2 U' B2 U) // no good
    - (F2 U' R2 D')
        - After (B2 L2), 1qt edges will be RD (bad) and FH (good): +0+1+0(+3)
            - (B2 L2 U F2 U') // no good
    - D (B2 D')
        - After (R2), 1qt edges will be RD (good) and FH (good): +0+0+2(+0)
            - (R2 U' B2 R2 L2 D') // no good
    - D (F2 U')
        - After (L2 U2 F2 B2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (L2 U2 F2 B2 U F2 U') // no good
    - D (F2 U)
        - After (F2 B2 U2 L2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (F2 B2 U2 L2 U' F2 U') // no good
    - D (R2 B2 D)
        - After (F2), 1qt edges will be RH (bad) and FD (good): +1+0+0(+3)
            - (F2 U B2 U') // no good

Optimal is 12. Found 12 on skeleton #1.

### 4b2, scramble 2

`R' U' F L2 F U' B2 L' F2 R' U2 F2 R2 D2 B U2 F U2 D2 B' R' U2 R' U' F`

4b2 2e, goal 12.

Skeleton #1 based on corner solution F2 U' R2 U' R2 F2 U2. L=6, 6 spare moves. RV corners on normal, FD corners on inverse.

- After R2 L2 B2, 1qt edges will be RV (good) and FD (bad): +2+0(+3)
    - **R2 L2 B2 U' B2 U R2 B2 R2 U2 R2 U2 // 12**
- After R2 L2 B2, 1qt edges will be RV (good) and FD (bad), fr=1: +2+2(+2)
    - R2 L2 B2 U B2 U2 B2 U // no good
- 1 more near-miss HTR
    - After (U2 B2 L2), 1qt edges will be FV (bad) and RH (good): +1+2(+3)
        - (U2 B2 L2 U F2 B2 R2 D') // no good

Skeleton #2 based on corner solution F2 U' R2 U' R2 U D' L2 U2. L=9, 3 spare moves. FV corners on normal.

- No variants with lower bound small enough.

Skeleton #3 based on corner solution F2 U' R2 U' R2 F2 D U. L=7, 5 spare moves. HH corners on normal.

- (U') F2 U'
    - After R2, 1qt edges will be RH (good) and FV (bad): +0+0+1(+3)
        - R2 U' R2 F2 U' // no good
- 5 more near-miss HTRs
    - (U') L2 B2 U
        - After R2, 1qt edges will be RH (good) and FD (bad): +1+0+0(+3)
            - R2 U R2 U // no good
    - (U') R2 B2 U
        - After B2 L2, 1qt edges will be RH (good) and FH (good): +1+1+1(+0)
            - B2 L2 U' R2 B2 U' // no good
    - F2 U' F2 L2 D
        - After B2 L2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - B2 L2 U R2 L2 D // no good
    - F2 U' R2 U'
        - After R2 F2, 1qt edges will be RH (good) and FH (good): +0+1+3(+0)
            - R2 F2 U R2 F2 R2 U' // no good
    - L2 B2 D B2 D
        - After L2, 1qt edges will be RH (good) and FH (good): +1+0+3(+0)
            - L2 U' L2 B2 R2 D // no good

Skeleton #4 based on corner solution F2 U' R2 U F2 U D F2 R2. L=8, 4 spare moves. RD corners on normal.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution F2 U' R2 U L2 U' D R2 U2 B2. L=10, 2 spare moves. DD corners on normal.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution F2 U R2 U D B2 D R2 B2 U2. L=9, 3 spare moves. RV corners on normal, FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution F2 U' F2 U D' F2 D R2 U2. L=9, 3 spare moves. RV corners on normal, FD corners on inverse.

- B2 D' F2 D
    - After L2 B2 L2, 1qt edges will be RV (good) and FH (good): +0+3+0(+0)
        - L2 B2 L2 U R2 U' // no good
- 3 more near-miss HTRs
    - (U2 L2 U' L2 U)
        - After (L2 B2 L2), 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
            - (L2 B2 L2 U L2 U') // no good
    - (U2 L2 U' R2 U')
        - After (R2 F2 R2), 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
            - (R2 F2 R2 U' L2 U') // no good
    - (U2 R2 U' F2 U')
        - After (R2 B2 R2), 1qt edges will be FD (good) and RH (good): +0+3+0(+0)
            - (R2 B2 R2 U' B2 U') // no good

Skeleton #8 based on corner solution D B2 D L2 U R2 B2 U. L=7, 5 spare moves. HH corners on normal, HH corners on inverse.

- (U') U
    - After L2 B2 L2 F2, 1qt edges will be RD (good) and FH (good): +0+3+2(+0)
        - L2 B2 L2 F2 U' F2 R2 L2 D // no good
- **D B2 D**
    - After R2, 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
        - **R2 U L2 B2 L2 B2 U L2 R2 // 12**
- 5 more near-miss HTRs
    - (U' L2 U)
        - After (F2 R2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 R2 B2 R2 U' B2 U) // no good
    - (U') U'
        - After R2 B2 R2 U2 B2, 1qt edges will be RD (good) and FD (good): +0+4+0(+1)
            - R2 B2 R2 U2 B2 U' B2 U' // no good
    - D (D')
        - After (B2 L2 B2 L2), 1qt edges will be FD (good) and RH (good): +0+3+2(+0)
            - (B2 L2 B2 L2 U' F2 R2 L2 D) // no good
    - D (D)
        - After (F2 L2 B2 U2 L2), 1qt edges will be FD (good) and RD (good): +0+4+0(+1)
            - (F2 L2 B2 U2 L2 U' L2 U') // no good
    - D B2 D
        - After L2, 1qt edges will be RH (good) and FH (good): +0+0+3(+0)
            - L2 U B2 L2 B2 L2 U' // no good

Hard to find solutions:

Skeleton #12 based on corner solution R2 U D' L2 D F2 D F2 D2. L=9, 3 spare moves. RD corners on inverse.

- **(U2 R2 U' L2 D')**
    - After (F2), 1qt edges will be RD (good) and FH (good): +0+0+2(+0)
        - **(F2 U F2 B2 D' R2) // 11**

Optimal is 11. Found 12 on skeleton #1. Findable but hard 11 on skeleton #12.

### 4b2, scramble 3

`R' U' F D F2 D2 L2 R B2 U2 R D2 L' U2 R2 F2 D' U2 L' F U' L' F R' U' F`

4b2 6e, goal 12.

Skeleton #1 based on corner solution U2 F2 U' L2 U' F2 U2. L=7, 5 spare moves. FV corners on normal, FV corners on inverse.

- After U2 L2 B2, 1qt edges will be FV (good) and RV (good), fr=1: +1+0(+2)
    - U2 L2 B2 U R2 D' // no good
- After B2 U2 L2 B2, 1qt edges will be FV (good) and RV (good): +2+0(+1)
    - **B2 U2 L2 B2 U' R2 D B2 R2 U2 R2 L2 // 12**
- After (U2 B2), 1qt edges will be FD (bad) and RV (good), fr=1: +0+0(+2)
    - **(U2 B2 U B2 D' R2 B2 R2 F2 L2 U2 F2) // 12**
- 1 more near-miss HTR
    - After (U2 B2), 1qt edges will be FD (bad) and RV (good): +0+2(+3)
        - (U2 B2 U' B2 U2 B2 D) // no good

Skeleton #2 based on corner solution U' B2 D R2 D L2 U'. L=7, 5 spare moves. HH corners on normal, HH corners on inverse.

- (D) U'
    - After B2, 1qt edges will be FH (bad) and RD (good), fr=1: +0+0+1(+3)
        - B2 U R2 F2 D' // no good
- 10 more near-miss HTRs
    - (D F2 U')
        - After (B2), 1qt edges will be RH (good) and FH (good): +0+0+4(+0)
            - (B2 U F2 U2 R2 L2 F2 D') // no good
    - (D F2 U)
        - After (F2 U2 B2), 1qt edges will be RH (good) and FH (good): +0+2+2(+0)
            - (F2 U2 B2 U R2 L2 B2 D) // no good
    - (D L2 B2 D')
        - After (L2 U2 B2 L2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (L2 U2 B2 L2 U F2 U') // no good
    - (D L2 B2 D)
        - After (F2 R2), 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - (F2 R2 U B2 U2 B2 U) // no good
    - U' (U)
        - After (B2 R2), 1qt edges will be FV (bad) and RH (good), fr=1: +0+1+1(+3)
            - (B2 R2 U B2 L2 U) // no good
    - U' B2 D
        - After B2 R2, 1qt edges will be RH (good) and FH (good): +0+1+2(+0)
            - B2 R2 U R2 U2 L2 U' // no good
    - U' B2 D'
        - After R2 U2 F2 L2, 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - R2 U2 F2 L2 U L2 U // no good
    - U' L2 B2 U
        - After R2 U2 L2, 1qt edges will be RH (good) and FH (good): +1+2+1(+0)
            - R2 U2 L2 U B2 L2 D // no good
    - U' L2 F2 U
        - After F2 U2 R2 B2, 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - F2 U2 R2 B2 U' F2 U // no good
    - U' L2 F2 U'
        - After R2 B2, 1qt edges will be RH (good) and FH (good): +1+1+2(+0)
            - R2 B2 U' F2 U2 B2 U' // no good

Skeleton #3 based on corner solution U' R2 D B2 U L2 D R2 B2 U2. L=9, 3 spare moves. RV corners on normal, HH corners on inverse.

- On normal: no variants with lower bound small enough.
- U' (U2 B2 L2 U)
    - After (B2 U2 B2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
        - (B2 U2 B2 U B2 U') // no good
- 3 more near-miss HTRs
    - (R2 U2 L2 U' R2 D)
        - After (F2), 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - (F2 U B2 U') // no good
    - (U2 L2 U L2 D')
        - After (B2 U2 F2), 1qt edges will be RH (good) and FH (good): +0+2+0(+0)
            - (B2 U2 F2 U' F2 U') // no good
    - (U2 L2 U L2 D)
        - After (B2), 1qt edges will be RH (good) and FH (good): +0+0+2(+0)
            - (B2 U' B2 U2 F2 U) // no good

Skeleton #4 based on corner solution U2 L2 U' R2 D' F2 U' F2 L2 D'. L=9, 3 spare moves. HH corners on normal, RV corners on inverse.

- (D) U2 L2 U
    - After B2 R2 U2 B2, 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
        - B2 R2 U2 B2 U' B2 U' // no good
- Linearly: no variants with lower bound small enough.
- 5 more near-miss HTRs
    - (D F2 L2 U)
        - After (B2), 1qt edges will be RV (good) and FH (good), fr=1: +1+0+1(+1)
            - (B2 U B2 L2 U) // no good
    - (D F2 R2 U)
        - After (L2), 1qt edges will be RV (good) and FV (good), fr=1: +1+0+0(+2)
            - (L2 U L2 U') // no good
    - (D R2 U')
        - After (B2), 1qt edges will be RD (bad) and FH (good), fr=1: +0+0+0(+2)
            - (B2 U' B2 U') // no good
    - (D) L2 U2 L2 U
        - After B2 R2, 1qt edges will be RD (good) and FH (good): +1+1+0(+0)
            - B2 R2 U B2 U' // no good
    - (D) R2 U2 R2 U
        - After F2, 1qt edges will be RD (good) and FD (good): +1+0+1(+1)
            - F2 U' R2 B2 D // no good

Skeleton #5 based on corner solution U2 F2 U R2 D U F2 D B2 U2. L=10, 2 spare moves. FV corners on normal, FV corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U2 B2 U' R2 D U' L2 D F2 L2 U2. L=10, 2 spare moves. FV corners on normal, FV corners on inverse.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution D' U' L2 D' R2 D' L2 D2. L=8, 4 spare moves. HH corners on inverse.

- U' (U2 F2 D)
    - After (R2 B2), 1qt edges will be RH (good) and FH (good): +0+1+2(+0)
        - (R2 B2 U R2 U2 L2 U) // no good
- On inverse, linearly: no variants with lower bound small enough.
- 2 more near-miss HTRs
    - U' (U2 B2 U')
        - After (B2 U2 B2), 1qt edges will be RH (good) and FH (good): +0+2+1(+0)
            - (B2 U2 B2 U' F2 R2 D') // no good
    - U' (U2 F2 D')
        - After (F2 U2 L2 F2), 1qt edges will be RH (good) and FH (good): +0+3+0(+0)
            - (F2 U2 L2 F2 U R2 U') // no good

Skeleton #8 based on corner solution B2 U' D' R2 U R2 U' L2 U2. L=9, 3 spare moves. FD corners on inverse.

- No variants with lower bound small enough.

Optimal is 12. Found 12 on skeleton #1.

### 4b2, scramble 4

`R' U' F D2 B' U' F2 B' U' L F2 R2 U2 L2 U2 F R2 F2 B R2 U2 R U2 R' U' F`

4b2 6e, goal 12.

Skeleton #1 based on corner solution R2 U' R2 U R2 F2 U2. L=6, 6 spare moves. RV corners on normal, RD corners on inverse.

- After R2 B2 L2 B2, 1qt edges will be RV (good) and FH (good), fr=1: +3+0(+1)
    - R2 B2 L2 B2 U B2 D' // no good
- After U2 R2 U2 L2, 1qt edges will be RV (good) and FV (good): +3+0(+1)
    - **U2 R2 U2 L2 U B2 D R2 F2 U2 F2 B2 // 12**
- After (R2 U2 L2), 1qt edges will be RH (bad) and FH (good): +1+2(+3)
    - **(R2 U2 L2 U' R2 L2 B2 U' B2 R2 B2 L2) // 12**
- After (F2 B2 U2 F2 R2), 1qt edges will be RD (good) and FH (good), fr=1: +3+0(+3)
    - **(F2 B2 U2 F2 R2 U' L2 D' L2 U2 R2 U2) // 12**
- 1 more near-miss HTR
    - After (B2 R2 U2 F2), 1qt edges will be RD (good) and FD (good): +2+0(+1)
        - (B2 R2 U2 F2 U L2 D) // no good

Skeleton #2 based on corner solution R2 U L2 D U B2 D' R2 F2 U2. L=9, 3 spare moves. RV corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #3 based on corner solution R2 U' B2 D U' B2 D' R2 U2. L=9, 3 spare moves. RV corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #4 based on corner solution R2 U' R2 U R2 U D' L2 U2. L=9, 3 spare moves. FV corners on normal.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution R2 U' R2 U' F2 U D F2 R2. L=8, 4 spare moves. RD corners on normal.

- R2 U' L2 D'
    - After B2, 1qt edges will be RD (good) and FD (good): +0+0+3(+1)
        - B2 U B2 R2 B2 U' // no good
- 1 more near-miss HTR
    - B2 L2 D F2 D
        - After L2, 1qt edges will be RD (good) and FD (good): +1+0+2(+1)
            - L2 U R2 L2 D // no good

Skeleton #6 based on corner solution R2 U' R2 U R2 F2 U D. L=7, 5 spare moves. HH corners on normal.

- No variants with lower bound small enough and a move left after HTR.

Skeleton #7 based on corner solution U F2 U F2 U R2 U' R2 F2. L=8, 4 spare moves. RD corners on normal, HH corners on inverse.

- U F2 U
    - After F2, 1qt edges will be RD (good) and FD (good): +0+0+1(+1)
        - F2 U B2 L2 D // no good
- 13 more near-miss HTRs
    - (B2 L2 D R2 U')
        - After (F2 R2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (F2 R2 U F2 U) // no good
    - (B2 R2 U L2 D')
        - After (B2), 1qt edges will be RH (good) and FV (bad): +1+0+0(+3)
            - (B2 U' L2 U) // no good
    - (F2 L2 D R2 U')
        - After (B2), 1qt edges will be RH (good) and FH (good): +1+0+1(+0)
            - (B2 U' R2 B2 U) // no good
    - (L2 D' L2 B2 U')
        - After (R2 L2 B2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
            - (R2 L2 B2 U' L2 U) // no good
    - (R2 U' L2 F2 D')
        - After (B2), 1qt edges will be RD (bad) and FH (good): +1+0+0(+3)
            - (B2 U' L2 U') // no good
    - U (B2 L2 U)
        - After (F2 R2 L2), 1qt edges will be FD (good) and RH (good): +1+2+1(+0)
            - (F2 R2 L2 U' F2 L2 U) // no good
    - U (F2 L2 D)
        - After (R2), 1qt edges will be FV (bad) and RD (good): +1+0+0(+3)
            - (R2 U' B2 U) // no good
    - U (L2 D')
        - After (L2 B2), 1qt edges will be FV (bad) and RH (good): +0+1+0(+3)
            - (L2 B2 U' F2 U') // no good
    - U (L2 D)
        - After (R2 F2 R2 U2 R2), 1qt edges will be FD (good) and RH (good): +0+4+0(+0)
            - (R2 F2 R2 U2 R2 U' B2 U) // no good
    - U (R2 U')
        - After (L2 B2), 1qt edges will be FD (good) and RD (good): +0+1+1(+1)
            - (L2 B2 U' L2 B2 U') // no good
    - U B2 D
        - After L2 B2, 1qt edges will be RH (bad) and FD (good): +0+1+0(+3)
            - L2 B2 U' F2 U' // no good
    - U L2 B2 D'
        - After B2 L2, 1qt edges will be RD (good) and FH (good): +1+1+2(+0)
            - B2 L2 U F2 B2 L2 D' // no good
    - U R2 B2 U'
        - After L2 F2, 1qt edges will be RD (good) and FH (good): +1+1+1(+0)
            - L2 F2 U F2 L2 U' // no good

Skeleton #8 based on corner solution U2 R2 U B2 D' R2 U' R2 F2 D'. L=9, 3 spare moves. HH corners on normal, RV corners on inverse.

- (U) U2 R2 U
    - After B2, 1qt edges will be FH (bad) and RD (good): +0+0+0(+3)
        - B2 U' B2 U' // no good
- On inverse: no variants with lower bound small enough.
- 4 more near-miss HTRs
    - (U) U2 F2 R2 U'
        - After L2, 1qt edges will be FD (good) and RH (good): +1+0+1(+0)
            - L2 U F2 L2 U' // no good
    - U2 F2 L2 D' L2 U
        - After F2, 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - F2 U R2 U // no good
    - U2 L2 D R2 B2 D
        - After L2 B2, 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - L2 B2 U' R2 U // no good
    - U2 R2 U B2 D'
        - After R2, 1qt edges will be RH (good) and FH (good): +0+0+0(+0)
            - R2 U' B2 U // no good

Hard to find solutions:

Skeleton #9 based on corner solution U R2 U L2 U F2 U F2 U2 R2. L=10, 2 spare moves. DD corners on normal, HH corners on inverse.

- **U L2 D**
    - After B2 L2, 1qt edges will be FD (good) and RV (good): +0+1+0(+0)
        - **B2 L2 U' F2 U' R2 U2 R2 B2 // 12**
- **U (B2 R2 U2 R2 U)**
    - After (F2), 1qt edges will be RD (good) and FH (good): +1+0+1(+0)
        - **(F2 U L2 B2 D' L2) // 12**

Optimal is 12. Found 12 on skeleton #1.

### 4b2, scramble 5

`R' U' F D' F B D2 B2 U' B' L F2 U F2 D2 F2 D2 R2 B2 L2 F2 D R' U' F`

4b2 4e, goal 12.

Skeleton #1 based on corner solution L2 U2 B2 U' F2 L2 U. L=6, 6 spare moves. HH corners on normal, DD corners on inverse.

- After B2 U2 R2, 1qt edges will be RH (good) and FH (good): +0+1(+0)
    - B2 U2 R2 U' F2 R2 U' // no good
- 1 more near-miss HTR
    - With no setup on inverse, 1qt edges will be FD (good) and RV (good): +0+6(+0)
        - (U F2 R2 F2 R2 B2 U2 R2 D') // no good

Skeleton #2 based on corner solution F2 D U B2 U' L2 D. L=7, 5 spare moves. HH corners on normal, FD corners on inverse.

- (U') B2 U
    - After R2 F2 L2 F2 B2, 1qt edges will be RD (good) and FH (good): +0+5+0(+0)
        - R2 F2 L2 F2 B2 U' B2 U // no good
- On inverse: no variants with lower bound small enough.
- 9 more near-miss HTRs
    - (U') F2 D
        - After F2 B2 R2 B2 L2, 1qt edges will be RD (good) and FH (good): +0+5+0(+0)
            - F2 B2 R2 B2 L2 U' R2 U // no good
    - (U') L2 B2 U
        - After L2 B2 R2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - L2 B2 R2 U' B2 U // no good
    - (U') L2 B2 U'
        - After R2 F2 L2, 1qt edges will be RD (good) and FD (good): +1+3+0(+1)
            - R2 F2 L2 U F2 U' // no good
    - (U') L2 F2 D
        - After R2 F2 L2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - R2 F2 L2 U' R2 U' // no good
    - (U') L2 F2 D'
        - After L2 B2 R2, 1qt edges will be RD (good) and FD (good): +1+3+0(+1)
            - L2 B2 R2 U R2 U' // no good
    - (U') R2 B2 U
        - After R2 B2 L2, 1qt edges will be RD (good) and FD (good): +1+3+0(+1)
            - R2 B2 L2 U' B2 U' // no good
    - (U') R2 B2 U'
        - After L2 F2 R2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - L2 F2 R2 U F2 U // no good
    - (U') R2 F2 D
        - After L2 F2 R2, 1qt edges will be RD (good) and FD (good): +1+3+0(+1)
            - L2 F2 R2 U' R2 U' // no good
    - (U') R2 F2 D'
        - After R2 B2 L2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - R2 B2 L2 U R2 U // no good

Skeleton #3 based on corner solution L2 D U L2 U' R2 F2 D. L=7, 5 spare moves. HH corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #4 based on corner solution L2 D' B2 U F2 U B2 D R2 F2. L=9, 3 spare moves. RD corners on normal, RD corners on inverse.

- B2 L2 D L2 U'
    - After L2, 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
        - L2 U F2 U2 B2 U' // no good
- On inverse: no variants with lower bound small enough.

Skeleton #5 based on corner solution U2 R2 D R2 U' L2 U' F2 D' R2. L=10, 2 spare moves. RD corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U2 B2 U D F2 U R2 F2 D. L=8, 4 spare moves. HH corners on normal.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution U2 R2 D U R2 U L2 D. L=8, 4 spare moves. HH corners on normal.

- (U') U2 B2 L2 D'
    - After L2 B2 R2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
        - L2 B2 R2 U B2 U' // no good
- 3 more near-miss HTRs
    - (U') U2 B2 R2 U'
        - After L2 B2 R2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - L2 B2 R2 U R2 U' // no good
    - (U') U2 F2 L2 D
        - After R2 B2 L2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - R2 B2 L2 U' B2 U' // no good
    - (U') U2 F2 R2 U
        - After R2 B2 L2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - R2 B2 L2 U' L2 U' // no good

Skeleton #8 based on corner solution U2 R2 D F2 U' L2 U' R2 D' F2. L=10, 2 spare moves. FD corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Optimal is 13. Found none.

## 4a2

### 4a2, scramble 1

`R' U' F L' R' D2 B2 D2 F2 L U2 R' U L2 D R2 B2 L2 U2 F' D2 R' D2 R' U' F`

4a2 4e, goal 12.

Skeleton #1 based on corner solution R2 U R2 U2 B2 U' L2. L=7, 5 spare moves. RD corners on inverse.

- After (R2), 1qt edges will be RV (bad) and FH (good): +0+2(+3)
    - (R2 U L2 F2 U2 R2 F2 D') // no good
- After (F2 L2), 1qt edges will be RH (bad) and FH (good): +1+1(+3)
    - **(F2 L2 U' B2 U2 F2 L2 D' F2 R2 F2 R2) // 12**

Skeleton #2 based on corner solution L2 D' F2 D U F2 U R2. L=8, 4 spare moves. RD corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #3 based on corner solution L2 D' F2 D' U' F2 U B2. L=8, 4 spare moves. RD corners on normal, RD corners on inverse.

- R2 U F2 U
    - After B2 L2 F2, 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
        - B2 L2 F2 U' F2 R2 D' // no good
- 5 more near-miss HTRs
    - (F2 R2 U B2 U')
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (F2 B2 U' R2 F2 D) // no good
    - (F2 R2 U B2 U)
        - After (R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (R2 L2 U R2 F2 D) // no good
    - (L2 U' B2 U')
        - After (R2 L2), 1qt edges will be RD (good) and FH (good): +0+2+1(+0)
            - (R2 L2 U' L2 F2 D) // no good
    - (L2 U' B2 U)
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +0+2+1(+0)
            - (F2 B2 U L2 F2 D') // no good
    - L2 D R2 B2 U
        - After R2 L2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - R2 L2 U R2 U' // no good

Skeleton #4 based on corner solution L2 D R2 U D L2 U' L2. L=8, 4 spare moves. RD corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution L2 D R2 U' D' L2 U' F2. L=8, 4 spare moves. RD corners on normal, RD corners on inverse.

- L2 D' R2 U'
    - After R2 B2 L2, 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
        - R2 B2 L2 U L2 B2 U // no good
- 5 more near-miss HTRs
    - (B2 L2 U' B2 U')
        - After (R2 L2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (R2 L2 U' R2 B2 U') // no good
    - (B2 L2 U' B2 U)
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +1+2+1(+0)
            - (F2 B2 U R2 B2 U') // no good
    - (R2 U B2 U')
        - After (L2 F2 R2), 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
            - (L2 F2 R2 U F2 L2 D') // no good
    - (R2 U B2 U)
        - After (B2 L2 F2), 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
            - (B2 L2 F2 U' F2 L2 U') // no good
    - R2 U' F2 L2 D
        - After F2 B2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - F2 B2 U R2 U // no good

Skeleton #6 based on corner solution D U' B2 U B2 U2 L2 U' F2. L=9, 3 spare moves. HH corners on inverse.

- U (L2 D')
    - After (F2 R2 U2 F2 R2), 1qt edges will be RH (good) and FH (good): +0+2+0(+0)
        - (F2 R2 U2 F2 R2 U L2 U') // no good
- On inverse, linearly: no variants with lower bound small enough and a move left after HTR.
- 1 more near-miss HTR
    - U (R2 U)
        - After (R2 B2 U2 L2 B2), 1qt edges will be RH (good) and FH (good): +0+2+0(+0)
            - (R2 B2 U2 L2 B2 U' R2 U') // no good

Skeleton #7 based on corner solution L2 D F2 U2 L2 D' R2 B2 U D'. L=9, 3 spare moves. HH corners on normal.

- No variants with lower bound small enough and a move left after HTR.

Optimal is 12. Found 12 on skeleton #1.

### 4a2, scramble 2

`R' U' F R B2 R' F' R D R2 D L' F' D L U2 L B2 R F2 U2 R2 D2 R' U' F`

4a2 4e, goal 12.

Skeleton #1 based on corner solution U R2 U2 F2 U. L=5, 7 spare moves. HH corners on normal, HH corners on inverse.

- After R2 L2, 1qt edges will be RH (good) and FV (bad): +2+1(+3)
    - R2 L2 U' F2 U2 F2 L2 U' // no good
- After R2 B2 L2, 1qt edges will be RH (good) and FD (bad): +3+1(+3)
    - **R2 B2 L2 U' F2 U2 F2 L2 U R2 F2 R2 // 12**
- After L2 B2 R2, 1qt edges will be RH (good) and FD (bad): +3+1(+3)
    - **L2 B2 R2 U' F2 U2 F2 L2 U L2 F2 L2 // 12**
- After (R2 B2 R2), 1qt edges will be RH (good) and FD (bad): +3+1(+3)
    - **(R2 B2 R2 U' R2 B2 U2 B2 U L2 F2 R2) // 12**
- After (L2 B2 L2), 1qt edges will be RH (good) and FD (bad): +3+1(+3)
    - **(L2 B2 L2 U' R2 B2 U2 B2 U R2 F2 L2) // 12**
- 1 more near-miss HTR
    - After (R2 B2 R2), 1qt edges will be RH (good) and FD (bad): +3+1(+3)
        - (R2 B2 R2 U B2 R2 U2 R2 U) // no good

Skeleton #2 based on corner solution U R2 U D R2 D. L=6, 6 spare moves. HH corners on normal, HH corners on inverse.

- (U') D
    - After B2, 1qt edges will be RD (good) and FD (good): +0+0+5(+1)
        - B2 U B2 U2 B2 U2 F2 D' // no good
- **(U) D**
    - After B2, 1qt edges will be RV (good) and FV (good), fr=1: +0+0+2(+2)
        - **B2 U F2 B2 D' F2 R2 U2 R2 F2 // 12**
- **U (D)**
    - After (R2 B2 U2 B2 R2), 1qt edges will be RD (good) and FH (good): +0+4+2(+0)
        - **(R2 B2 U2 B2 R2 U F2 B2 D' R2) // 12**
    - After (L2 F2 U2 B2 R2), 1qt edges will be RD (good) and FH (good): +0+4+2(+0)
        - **(L2 F2 U2 B2 R2 U F2 B2 D' L2) // 12**
- 6 more near-miss HTRs
    - (U' B2 L2 D')
        - After (F2 B2), 1qt edges will be RH (good) and FH (good): +1+2+2(+0)
            - (F2 B2 U L2 U2 L2 U') // no good
    - (U') D'
        - After B2 U2 F2, 1qt edges will be RD (good) and FD (good): +0+2+2(+1)
            - B2 U2 F2 U' F2 B2 D // no good
    - U (D')
        - After (L2 F2), 1qt edges will be RD (good) and FH (good), fr=1: +0+1+2(+2)
            - (L2 F2 U F2 B2 D') // no good
    - U (D)
        - After (B2 U2 R2 B2), 1qt edges will be RD (good) and FH (good): +0+3+2(+0)
            - (B2 U2 R2 B2 U F2 B2 D') // no good
    - U R2 U
        - After R2 L2, 1qt edges will be RH (good) and FH (good): +0+2+3(+0)
            - R2 L2 U' R2 U2 F2 R2 U // no good
    - U R2 U'
        - After F2 B2, 1qt edges will be RH (good) and FH (good): +0+2+3(+0)
            - F2 B2 U R2 U2 F2 R2 U // no good

Skeleton #3 based on corner solution U' F2 U D B2 D'. L=6, 6 spare moves. HH corners on normal, HH corners on inverse.

- With the premove (U): no variants with lower bound small enough.
- Linearly: no variants with lower bound small enough.
- U' (D)
    - After (R2), 1qt edges will be FD (good) and RH (good): +0+0+6(+0)
        - (R2 U R2 U2 B2 R2 U2 F2 D) // no good
- On inverse, linearly: no variants with lower bound small enough and a move left after HTR.

Skeleton #4 based on corner solution U' F2 U D B2 D'. L=6, 6 spare moves. HH corners on normal, HH corners on inverse.

- With the premove (U): no variants with lower bound small enough.
- U B2 U
    - After R2 L2, 1qt edges will be RH (good) and FH (good): +0+2+3(+0)
        - R2 L2 U R2 B2 R2 L2 D // no good
- On inverse, with the premove U: no variants with lower bound small enough.
- 5 more near-miss HTRs
    - (U B2 L2 U)
        - After (R2 B2 L2), 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - (R2 B2 L2 U' F2 L2 D) // no good
    - (U F2 R2 U')
        - After (F2 L2 B2), 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - (F2 L2 B2 U B2 R2 D) // no good
    - (U L2 U)
        - After (L2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+3+1(+0)
            - (L2 B2 R2 U' R2 B2 U) // no good
    - (U R2 U)
        - After (B2 L2 F2), 1qt edges will be RH (good) and FV (bad): +0+3+0(+3)
            - (B2 L2 F2 U' B2 U) // no good
    - U B2 U'
        - After F2 B2, 1qt edges will be RH (good) and FH (good): +0+2+3(+0)
            - F2 B2 U' R2 B2 R2 L2 D' // no good

Skeleton #5 based on corner solution U L2 D U L2 D. L=6, 6 spare moves. HH corners on normal, HH corners on inverse.

- With the premove (U'): no variants with lower bound small enough.
- Linearly: no variants with lower bound small enough and a move left after HTR.
- U' (D')
    - After (F2 L2), 1qt edges will be RV (bad) and FH (good): +0+1+2(+3)
        - (F2 L2 U' F2 B2 D) // no good
- 4 more near-miss HTRs
    - (U' B2 D')
        - After (F2 R2 F2 R2 L2), 1qt edges will be RH (good) and FH (good): +0+5+0(+0)
            - (F2 R2 F2 R2 L2 U B2 U') // no good
    - (U' L2 B2 D')
        - After (L2 F2 B2 L2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (L2 F2 B2 L2 U' L2 U') // no good
    - (U' L2 B2 D)
        - After (R2 L2), 1qt edges will be RH (good) and FH (good): +1+2+2(+0)
            - (R2 L2 U B2 R2 L2 D') // no good
    - (U' R2 F2 U')
        - After (R2 L2), 1qt edges will be RH (good) and FH (good): +1+2+2(+0)
            - (R2 L2 U' F2 B2 L2 D) // no good

Skeleton #6 based on corner solution R2 U D' B2 U L2 U2 B2 D. L=9, 3 spare moves. HH corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #7 based on corner solution U R2 U2 F2 U F2 D U' R2. L=9, 3 spare moves. FD corners on normal, HH corners on inverse.

- U F2 U2 R2 U
    - After R2, 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
        - R2 U' R2 F2 R2 U // no good
- 5 more near-miss HTRs
    - U' (B2 D')
        - After (F2 R2 F2), 1qt edges will be FD (good) and RV (good): +0+3+0(+0)
            - (F2 R2 F2 U' F2 U') // no good
    - U' (B2 D)
        - After (R2 F2 R2), 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
            - (R2 F2 R2 U B2 U) // no good
    - U' (F2 U')
        - After (F2 R2 F2), 1qt edges will be FD (good) and RV (good): +0+3+0(+0)
            - (F2 R2 F2 U' L2 U') // no good
    - U' (F2 U)
        - After (L2 B2 L2), 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
            - (L2 B2 L2 U L2 U) // no good
    - U' R2 U2 F2 U'
        - After R2, 1qt edges will be FD (good) and RH (good): +0+0+3(+0)
            - R2 U' R2 F2 R2 U // no good

Skeleton #8 based on corner solution U R2 U2 F2 U R2 U D' F2. L=9, 3 spare moves. RD corners on normal.

- No variants with lower bound small enough.

Optimal is 12. Found 12 on skeleton #1.

### 4a2, scramble 3

`R' U' F U' D2 F D2 L2 F R2 L2 D' R' U2 L D2 F2 R2 D2 B2 D' L2 D' R' U' F`

4a2 2e, goal 12.

Skeleton #1 based on corner solution L2 D L2 U2 B2 D' F2 R2 U2. L=8, 4 spare moves. FV corners on normal, RD corners on inverse.

- On normal: no variants with lower bound small enough.
- After (U2 B2), 1qt edges will be RD (good) and FD (good): +0+3(+1)
    - **(U2 B2 U' F2 R2 B2 R2 U2 B2 U' L2 B2) // 12**
    - (U2 B2 U' B2 L2 F2 R2 U2 F2 D) // no good

Skeleton #2 based on corner solution L2 D F2 U' D' B2 U' R2 U2. L=9, 3 spare moves. FV corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #3 based on corner solution R2 U' L2 U D L2 D B2 U2. L=9, 3 spare moves. FV corners on normal, RD corners on inverse.

- On normal: no variants with lower bound small enough.
- (U2 B2 U' B2 U')
    - After (R2 B2 L2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
        - (R2 B2 L2 U R2 U') // no good
- 1 more near-miss HTR
    - (U2 B2 U' F2 U)
        - After (L2 B2 R2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (L2 B2 R2 U' L2 U') // no good

Skeleton #4 based on corner solution R2 U F2 U D B2 D' F2 U2. L=9, 3 spare moves. FV corners on normal, RD corners on inverse.

- L2 D F2 D'
    - After L2 F2 R2, 1qt edges will be FV (good) and RH (good): +0+3+0(+0)
        - L2 F2 R2 U B2 U // no good
- 1 more near-miss HTR
    - (U2 F2 U B2 U)
        - After (R2 B2 L2), 1qt edges will be RD (good) and FH (good): +0+3+0(+0)
            - (R2 B2 L2 U' R2 U) // no good

Skeleton #5 based on corner solution L2 D' R2 U' D' R2 U L2 U2. L=9, 3 spare moves. FV corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution L2 D L2 U2 B2 D' F2 L2 U D. L=9, 3 spare moves. HH corners on normal.

- (U') R2 U
    - After B2 U2 L2, 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
        - B2 U2 L2 U' B2 U' // no good
- Linearly: no variants with lower bound small enough and a move left after HTR.
- 1 more near-miss HTR
    - (U') R2 U'
        - After L2 U2 B2, 1qt edges will be RV (bad) and FH (good): +0+0+0(+3)
            - L2 U2 B2 U B2 U' // no good

Skeleton #7 based on corner solution L2 D L2 U2 B2 D R2 U D R2 F2. L=10, 2 spare moves. FD corners on normal.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution U D' L2 F2 U B2 U2 R2 U' R2 U2. L=10, 2 spare moves. HH corners on inverse.

- No variants with lower bound small enough.

Optimal is 12. Found 12 on skeleton #1.

### 4a2, scramble 4

`R' U' F R' F' U' L2 D' F2 D2 B2 D L2 U' B2 R D L2 R' F2 U F U R' U' F`

4a2 4e, goal 12.

Skeleton #1 based on corner solution B2 L2 U B2 U2 L2 U' R2. L=7, 5 spare moves. RD corners on inverse.

- After (R2), 1qt edges will be RV (bad) and FH (good): +0+1(+3)
    - (R2 U' L2 U2 L2 B2 D) // no good

Skeleton #2 based on corner solution R2 D L2 U' D' L2 U' F2. L=8, 4 spare moves. RD corners on normal, RD corners on inverse.

- R2 D' L2 U'
    - After R2 L2, 1qt edges will be RD (good) and FD (good): +0+2+0(+1)
        - R2 L2 U' L2 U // no good
- 4 more near-miss HTRs
    - (F2 L2 U' F2 D)
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (F2 B2 U L2 U') // no good
    - L2 U' L2 D'
        - After B2 R2 F2, 1qt edges will be RD (good) and FD (good): +0+3+0(+1)
            - B2 R2 F2 U L2 U' // no good
    - L2 U' R2 U'
        - After F2 R2 B2, 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
            - F2 R2 B2 U R2 B2 U // no good
    - R2 D' F2 R2 D'
        - After F2 B2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - F2 B2 U' R2 U // no good

Skeleton #3 based on corner solution R2 D' F2 D' U' B2 U B2. L=8, 4 spare moves. RD corners on normal, RD corners on inverse.

- R2 D B2 U
    - After R2 B2 L2, 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
        - R2 B2 L2 U' B2 R2 U' // no good
- 6 more near-miss HTRs
    - (F2 R2 U B2 D')
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - (F2 B2 U' L2 U) // no good
    - (L2 U' F2 U')
        - After (F2 B2), 1qt edges will be RD (good) and FH (good): +0+2+1(+0)
            - (F2 B2 U' L2 B2 D) // no good
    - (L2 U' F2 U)
        - After (R2 L2), 1qt edges will be RD (good) and FH (good): +0+2+1(+0)
            - (R2 L2 U L2 B2 D) // no good
    - (R2 U' L2 U')
        - After (L2 B2 R2), 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
            - (L2 B2 R2 U R2 B2 D) // no good
    - (R2 U' L2 U)
        - After (B2 R2 F2), 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
            - (B2 R2 F2 U' R2 B2 U) // no good
    - L2 U L2 B2 U'
        - After R2 L2, 1qt edges will be RD (good) and FH (good): +1+2+0(+0)
            - R2 L2 U' R2 U' // no good

Skeleton #4 based on corner solution R2 D' F2 D U B2 U R2. L=8, 4 spare moves. RD corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution R2 D R2 U D R2 U' L2. L=8, 4 spare moves. RD corners on normal, RD corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution R2 D F2 U2 R2 D' R2 F2 U D'. L=9, 3 spare moves. HH corners on normal.

- No variants with lower bound small enough and a move left after HTR.

Skeleton #7 based on corner solution D U' R2 F2 U L2 U2 F2 U' B2. L=9, 3 spare moves. HH corners on inverse.

- **U (L2 U)**
    - After (R2 U2 F2), 1qt edges will be RH (good) and FD (bad): +0+0+0(+3)
        - **(R2 U2 F2 U' B2 U' L2 F2 L2) // 12**
- **U (L2 U')**
    - After (F2 U2 R2), 1qt edges will be RH (good) and FD (bad): +0+0+0(+3)
        - **(F2 U2 R2 U B2 U' L2 F2 L2) // 12**
    - After (R2 B2 U2 R2 F2), 1qt edges will be RH (good) and FH (good): +0+2+0(+0)
        - (R2 B2 U2 R2 F2 U F2 U') // no good
- On inverse, linearly: no variants with lower bound small enough and a move left after HTR.
- 5 more near-miss HTRs
    - U (B2 L2 U')
        - After (R2 B2 U2 B2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (R2 B2 U2 B2 U' R2 U') // no good
    - U (B2 L2 U)
        - After (B2 L2 U2 R2), 1qt edges will be RH (good) and FH (good): +1+1+0(+0)
            - (B2 L2 U2 R2 U L2 U') // no good
    - U (F2 R2 D')
        - After (B2 U2 L2), 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - (B2 U2 L2 U B2 U') // no good
    - U (F2 R2 D)
        - After (R2 U2 F2), 1qt edges will be RH (good) and FH (good): +1+0+0(+0)
            - (R2 U2 F2 U' F2 U') // no good
    - U (R2 D')
        - After (B2 U2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+1+0(+0)
            - (B2 U2 B2 R2 U' L2 U') // no good

Optimal is 12. Found 12 on skeleton #7.

### 4a2, scramble 5

`R' U' F D' L' U' B2 R2 U2 R2 F U' D2 F2 B2 L F2 R' B2 L' B2 R2 D2 R' U' F`

4a2 4e, goal 12.

Skeleton #1 based on corner solution U2 F2 U B2 U2 R2 U' R2 U2. L=9, 3 spare moves. RV corners on normal, FV corners on inverse.

- After F2 U2 B2, 1qt edges will be RV (good) and FH (good), fr=1: +1+1(+1)
    - F2 U2 B2 U R2 U2 L2 B2 D' // no good
- 1 more near-miss HTR
    - After (U2 L2), 1qt edges will be FV (good) and RH (good): +0+1(+0)
        - (U2 L2 U' R2 U2 L2 B2 U') // no good

Skeleton #2 based on corner solution U2 F2 U B2 U2 R2 U' R2 U D. L=10, 2 spare moves. HH corners on normal.

- (U') U2 B2 U
    - After B2 U2 R2, 1qt edges will be RH (good) and FH (good): +0+0+0(+0)
        - B2 U2 R2 U' R2 U' // no good
- 3 more near-miss HTRs
    - (U') U2 B2 U'
        - After R2 U2 B2, 1qt edges will be RH (good) and FH (good): +0+0+0(+0)
            - R2 U2 B2 U R2 U' // no good
    - (U') U2 F2 U
        - After L2 U2 B2, 1qt edges will be RH (good) and FH (good): +0+0+0(+0)
            - L2 U2 B2 U' L2 U' // no good
    - (U') U2 F2 U'
        - After B2 U2 L2, 1qt edges will be RH (good) and FH (good): +0+0+0(+0)
            - B2 U2 L2 U L2 U' // no good

Skeleton #3 based on corner solution U' D' B2 R2 U L2 U2 F2 U' B2 U2. L=10, 2 spare moves. HH corners on inverse.

- No variants with lower bound small enough and a move left after HTR.

Optimal is 14. Found none.

## 4a1

### 4a1, scramble 1

`R' U' F L2 B' D2 F2 D2 U2 F2 R2 F' D' B' L2 D' R F2 D B2 F2 R' U' F`

4a1 2e, goal 12.

Skeleton #1 based on corner solution U D L2 U F2 R2. L=5, 7 spare moves. FD corners on normal, HH corners on inverse.

- U
    - After L2 F2 R2, 1qt edges will be FD (good) and RV (bad): +0+3+1(+3)
        - L2 F2 R2 U' L2 F2 U' // no good
- On inverse, with the premove U': no variants with lower bound small enough.
- **(F2 D)**
    - After (L2), 1qt edges will be RH (good) and FV (bad): +0+0+2(+3)
        - **(L2 U' R2 L2 D R2 F2 L2 D2) // 11**
- 3 more near-miss HTRs
    - (B2 U)
        - After (F2 R2), 1qt edges will be RV (bad) and FH (good): +0+1+3(+3)
            - (F2 R2 U F2 R2 F2 U') // no good
    - (F2 D)
        - After (L2), 1qt edges will be RH (good) and FV (bad): +0+0+2(+3)
            - (L2 U R2 L2 D) // no good
    - (R2 F2 D')
        - After (B2), 1qt edges will be RD (bad) and FH (good): +1+0+3(+3)
            - (B2 U F2 L2 B2 D) // no good

Skeleton #2 based on corner solution U2 B2 D F2 L2 U D'. L=6, 6 spare moves. HH corners on normal, FV corners on inverse.

- **(U)**
    - After U2 F2, 1qt edges will be RH (good) and FD (bad): +0+0(+3)
        - **U2 F2 U R2 U' L2 B2 R2 F2 B2 // 11**
    - After U2 B2 L2 F2 R2, 1qt edges will be RH (good) and FH (good): +3+0(+0)
        - U2 B2 L2 F2 R2 U' B2 U // no good
- **U2 F2 U**
    - After R2, 1qt edges will be RH (good) and FH (good): +0+0+5(+0)
        - **R2 U' F2 B2 R2 B2 L2 U' // 11**
- **(U)**
    - After (L2 B2 R2 F2 B2), 1qt edges will be FV (good) and RH (good): +0+5+0(+0)
        - **(L2 B2 R2 F2 B2 U R2 U' F2 U2) // 11**
    - After (F2 B2 R2 B2 L2), 1qt edges will be FV (good) and RH (good): +0+5+0(+0)
        - **(F2 B2 R2 B2 L2 U R2 U' F2 U2) // 11**
- 3 more near-miss HTRs
    - (U')
        - After (F2 B2 U2 L2 B2 L2), 1qt edges will be FV (good) and RH (good): +0+6+0(+0)
            - (F2 B2 U2 L2 B2 L2 U F2 U') // no good
    - (U)
        - After (L2 F2 L2 U2 F2 B2), 1qt edges will be FV (good) and RH (good): +0+6+0(+0)
            - (L2 F2 L2 U2 F2 B2 U' F2 U') // no good
    - U2 F2 U
        - After R2, 1qt edges will be RH (good) and FH (good): +0+0+5(+0)
            - R2 U' R2 F2 R2 F2 B2 D // no good

Skeleton #3 based on corner solution F2 U D L2 U' F2 L2. L=6, 6 spare moves. FD corners on normal, FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #4 based on corner solution U2 R2 U D' R2 U' F2. L=7, 5 spare moves. FD corners on normal, RV corners on inverse.

- **U2 R2 U'**
    - After L2 F2 R2, 1qt edges will be FD (good) and RH (good): +0+3+1(+0)
        - **L2 F2 R2 U' R2 B2 D' B2 // 11**
        - L2 F2 R2 U' L2 F2 U // no good
- **(B2 U)**
    - After (R2 F2), 1qt edges will be RV (good) and FH (good): +0+1+3(+0)
        - **(R2 F2 U F2 L2 B2 D R2 U2) // 11**
- 2 more near-miss HTRs
    - (B2 U)
        - After (L2 B2), 1qt edges will be RV (good) and FH (good): +0+1+3(+0)
            - (L2 B2 U' L2 F2 R2 D') // no good
    - (R2 F2 D')
        - After (R2), 1qt edges will be RV (good) and FV (good): +1+0+3(+1)
            - (R2 U' R2 B2 R2 U') // no good

Skeleton #5 based on corner solution U2 B2 D F2 D U' F2. L=7, 5 spare moves. RD corners on normal, FV corners on inverse.

- U2 B2 D
    - After B2, 1qt edges will be RH (bad) and FD (good): +0+0+2(+3)
        - B2 U' F2 B2 D' // no good
- 1 more near-miss HTR
    - (R2 U)
        - After (L2 F2 R2), 1qt edges will be FV (good) and RH (good): +0+3+1(+0)
            - (L2 F2 R2 U R2 F2 U') // no good

Skeleton #6 based on corner solution R2 U2 B2 U D F2 D' F2 R2. L=8, 4 spare moves. FD corners on normal, DD corners on inverse.

- L2 U2 B2 U'
    - After F2 B2, 1qt edges will be FD (good) and RD (good): +0+2+0(+1)
        - F2 B2 U' F2 U' // no good
- 2 more near-miss HTRs
    - (L2 F2 D)
        - After (L2), 1qt edges will be FV (good) and RD (good): +1+0+2(+0)
            - (L2 U' R2 L2 D) // no good
    - U2 B2 U2 L2 U
        - After F2 B2, 1qt edges will be FD (good) and RD (good): +1+2+0(+1)
            - F2 B2 U' F2 U' // no good

Skeleton #7 based on corner solution U2 B2 D' R2 U D R2 F2 U2. L=8, 4 spare moves. FV corners on normal, FV corners on inverse.

- On normal: no variants with lower bound small enough.
- (U2 F2 U)
    - After (R2 L2), 1qt edges will be FD (bad) and RH (good), fr=1: +0+2+0(+2)
        - (R2 L2 U L2 U) // no good

Skeleton #8 based on corner solution R2 U D B2 U2 L2 U' B2. L=8, 4 spare moves. FD corners on normal, RD corners on inverse.

- R2 U'
    - After R2 F2 L2, 1qt edges will be FD (good) and RH (good): +0+3+1(+0)
        - R2 F2 L2 U L2 F2 U2 B2 D' // no good
- 2 more near-miss HTRs
    - (B2 U')
        - After (L2 F2 U2 F2), 1qt edges will be RD (good) and FH (good): +0+1+3(+0)
            - (L2 F2 U2 F2 U F2 R2 B2 D') // no good
    - (B2 U)
        - After (F2 R2 U2 L2), 1qt edges will be RD (good) and FH (good): +0+1+3(+0)
            - (F2 R2 U2 L2 U' F2 R2 F2 U') // no good

Optimal is 11. Found 11 on skeleton #1.

### 4a1, scramble 2

`R' U' F U2 R2 U2 R' U' D2 B' D L' U2 L2 U' L2 D L2 D L2 F2 U F2 R' U' F`

4a1 4e, goal 12.

Skeleton #1 based on corner solution U2 L2 D F2 U2 R2. L=6, 6 spare moves. DD corners on normal, RV corners on inverse.

- After B2 R2 U2 B2, 1qt edges are FD (good) and RD (good): +2(+2)
    - **B2 R2 U2 B2 U L2 F2 U2 R2 B2 D2 // 11**
- After F2 L2 U2 F2, 1qt edges are FD (good) and RD (good): +2(+2)
    - **F2 L2 U2 F2 D' R2 F2 R2 F2 U2 F2 L2 // 12**
- After B2 U2 B2 U2 R2, 1qt edges are FD (good) and RD (good): +3(+2)
    - **B2 U2 B2 U2 R2 U' L2 F2 U2 R2 B2 D2 // 12**
- After R2 L2 F2 L2 U2 B2, 1qt edges are FD (good) and RD (good): +4(+2)
    - R2 L2 F2 L2 U2 B2 U' // no good
- After B2 U2 B2 L2 U2 R2, 1qt edges are FD (good) and RD (good): +4(+2)
    - **B2 U2 B2 L2 U2 R2 U' L2 F2 U2 B2 D2 // 12**
- After (U2 F2 U2 B2 R2), 1qt edges are RD (bad) and FV (good): +2(+3)
    - **(U2 F2 U2 B2 R2 U L2 U2 R2 F2 D2 B2) // 12**
- After (U2 F2 L2 U2 B2 R2), 1qt edges are RD (bad) and FV (good), fr=1: +3(+2)
    - **(U2 F2 L2 U2 B2 R2 U' F2 D2 R2 B2) // 11**
- After (R2 B2 U2 F2 R2 B2 L2), 1qt edges are RD (bad) and FV (good), fr=1: +4(+2)
    - **(R2 B2 U2 F2 R2 B2 L2 D B2 D2 L2 F2) // 12**
- After (L2 F2 U2 F2 R2 F2 R2), 1qt edges are RD (bad) and FV (good), fr=1: +4(+2)
    - **(L2 F2 U2 F2 R2 F2 R2 D F2 U2 L2 F2) // 12**
- 1 more near-miss HTR
    - After (U2 L2 U2 L2 F2), 1qt edges are RD (bad) and FV (good), fr=1: +2(+2)
        - (U2 L2 U2 L2 F2 D) // no good

Skeleton #2 based on corner solution U D F2 U F2 U2 R2. L=7, 5 spare moves. DD corners on normal, HH corners on inverse.

- On normal: no variants with lower bound small enough.
- U'
    - After (U2 L2 B2 U2 L2 F2), 1qt edges will be RH (good) and FH (good): +3+1(+0)
        - (U2 L2 B2 U2 L2 F2 U R2 B2 U') // no good
- On inverse, linearly: no variants with lower bound small enough.

Skeleton #3 based on corner solution U2 L2 D B2 U D B2. L=7, 5 spare moves. RD corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Skeleton #4 based on corner solution R2 U D B2 D' B2 U2 L2. L=8, 4 spare moves. DD corners on normal, RD corners on inverse.

- **L2 D**
    - After B2 R2 F2, 1qt edges will be FD (good) and RV (good): +0+3+0(+0)
        - **B2 R2 F2 U' B2 U' R2 D2 B2 // 11**
- L2 D'
    - After L2 B2 R2, 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
        - L2 B2 R2 U B2 U // no good
- **(B2 U2 L2 U)**
    - After (F2), 1qt edges will be RD (good) and FH (good): +0+0+3(+0)
        - **(F2 U B2 L2 F2 D' R2) // 11**
- 4 more near-miss HTRs
    - (B2 U2 L2 U)
        - After (F2), 1qt edges will be RD (good) and FH (good): +0+0+3(+0)
            - (F2 U F2 R2 F2 U) // no good
    - (F2 U2 L2 D)
        - After (B2), 1qt edges will be RD (good) and FD (good): +0+0+3(+1)
            - (B2 U R2 F2 R2 U') // no good
    - R2 U
        - After F2 L2 B2, 1qt edges will be FD (good) and RV (good): +0+3+0(+0)
            - F2 L2 B2 U' L2 U' // no good
    - R2 U'
        - After L2 B2 R2, 1qt edges will be FV (good) and RD (good): +0+3+0(+0)
            - L2 B2 R2 U R2 U // no good

Skeleton #5 based on corner solution U2 L2 D F2 D U F2. L=7, 5 spare moves. FD corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Skeleton #6 based on corner solution U2 L2 D' R2 D U L2 U2. L=8, 4 spare moves. FV corners on normal, RV corners on inverse.

- **U2 R2 U'**
    - After F2 R2, 1qt edges will be FV (good) and RV (good): +0+1+2(+1)
        - **F2 R2 U' R2 L2 D' B2 L2 U2 // 12**
        - F2 R2 U R2 L2 D // no good
- On inverse: no variants with lower bound small enough.

Skeleton #7 based on corner solution U2 B2 L2 U' L2 D' U' R2 U2. L=8, 4 spare moves. RV corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution U2 L2 D B2 U2 L2 D U'. L=8, 4 spare moves. HH corners on normal, RV corners on inverse.

- (U)
    - After L2 U2 L2, 1qt edges will be RH (good) and FH (good): +1+1(+0)
        - L2 U2 L2 U' R2 F2 U2 F2 D // no good
- **(U')**
    - After U2 L2, 1qt edges will be RH (good) and FH (good): +0+2(+0)
        - **U2 L2 U F2 R2 U2 B2 L2 U' L2 R2 // 12**
- **(U')**
    - After (R2 L2), 1qt edges will be RV (good) and FH (good): +0+2+2(+0)
        - **(R2 L2 U R2 F2 U2 L2 B2 U' R2 D2) // 12**
- 5 more near-miss HTRs
    - (U')
        - After (R2 L2), 1qt edges will be RV (good) and FH (good), fr=1: +0+2+1(+1)
            - (R2 L2 U R2 U2 L2 B2 U) // no good
    - (U)
        - After (R2 L2), 1qt edges will be RV (good) and FH (good), fr=1: +0+2+1(+1)
            - (R2 L2 U B2 U2 F2 L2 D) // no good
    - R2 U2 L2 D
        - After B2 U2 L2, 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - B2 U2 L2 U F2 B2 D' // no good
    - R2 U2 L2 D'
        - After R2 U2 F2, 1qt edges will be RH (good) and FH (good): +1+0+2(+0)
            - R2 U2 F2 U F2 B2 D // no good
    - U2 L2 D
        - After B2 U2 B2 R2, 1qt edges will be RH (good) and FH (good): +0+1+2(+0)
            - B2 U2 B2 R2 U R2 L2 D' // no good

Optimal is 11. Found 11 on skeleton #1.

### 4a1, scramble 3

`R' U' F U R U' D' L' F U2 B U R2 F' R2 F2 B' D2 R2 F' R2 B2 U2 R' U' F`

4a1 6e, goal 12.

Skeleton #1 based on corner solution D U B2 U' L2. L=5, 7 spare moves. RD corners on normal, HH corners on inverse.

- D
    - After B2 L2 B2, 1qt edges will be RD (good) and FH (good): +0+3+4(+0)
        - B2 L2 B2 U' L2 U2 B2 R2 F2 D // no good
- 3 more near-miss HTRs
    - (F2 L2 D')
        - After (F2), 1qt edges will be RV (bad) and FH (good): +1+0+3(+3)
            - (F2 U R2 F2 R2 U) // no good
    - D'
        - After F2 B2 U2 F2 R2 B2, 1qt edges will be RD (good) and FH (good): +0+6+0(+0)
            - F2 B2 U2 F2 R2 B2 U' R2 U // no good
    - D'
        - After (F2 L2 B2 R2 B2), 1qt edges will be RH (good) and FD (bad): +4+0(+3)
            - (F2 L2 B2 R2 B2 U F2 U) // no good

Skeleton #2 based on corner solution U2 R2 D' L2 U D'. L=6, 6 spare moves. HH corners on normal, RV corners on inverse.

- With the premove (U): no variants with lower bound small enough.
- Linearly: no variants with lower bound small enough.
- (U)
    - After (L2 B2 R2), 1qt edges will be RV (good) and FV (good): +0+3+1(+1)
        - (L2 B2 R2 U F2 R2 U) // no good

Skeleton #3 based on corner solution R2 U D B2 U R2. L=6, 6 spare moves. RD corners on normal, RD corners on inverse.

- **R2 U**
    - After R2 B2 R2, 1qt edges will be RD (good) and FH (good): +0+3+3(+0)
        - **R2 B2 R2 U R2 B2 U2 R2 D' L2 // 12**
    - After L2 B2 L2, 1qt edges will be RD (good) and FH (good): +0+3+3(+0)
        - L2 B2 L2 U R2 F2 U2 L2 U // no good
- **(L2 D)**
    - After (R2 U2 B2 R2), 1qt edges will be RD (good) and FH (good): +0+3+3(+0)
        - **(R2 U2 B2 R2 U' R2 B2 R2 U' R2) // 12**
- 1 more near-miss HTR
    - (L2 D)
        - After (L2 U2 F2 L2), 1qt edges will be RD (good) and FH (good): +0+3+3(+0)
            - (L2 U2 F2 L2 U' B2 L2 B2 U) // no good

Skeleton #4 based on corner solution R2 U2 F2 U D' B2 D' R2 B2. L=8, 4 spare moves. RD corners on normal, DD corners on inverse.

- B2 U2 R2 U'
    - After B2 R2 B2, 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
        - B2 R2 B2 U F2 L2 U // no good
- **B2 U2 F2 L2 U**
    - After R2 L2, 1qt edges will be RD (good) and FD (good): +1+2+0(+1)
        - **R2 L2 U F2 U' L2 B2 // 12**
- **(B2 L2 D)**
    - After (R2), 1qt edges will be FV (good) and RV (good): +1+0+2(+1)
        - **(R2 U' F2 B2 D' L2 F2 U2 B2) // 12**
- 3 more near-miss HTRs
    - (B2 L2 D)
        - After (R2), 1qt edges will be FV (good) and RV (good): +1+0+2(+1)
            - (R2 U F2 B2 D) // no good
    - F2 U2 B2 R2 D
        - After R2 L2, 1qt edges will be RD (good) and FD (good): +1+2+0(+1)
            - R2 L2 U R2 U // no good
    - F2 U2 L2 U'
        - After L2 B2 L2, 1qt edges will be RD (good) and FH (good): +0+3+1(+0)
            - L2 B2 L2 U F2 R2 U' // no good

Skeleton #5 based on corner solution U2 F2 U D' B2 D R2 F2. L=7, 5 spare moves. RD corners on normal, FV corners on inverse.

- U2 B2 D'
    - After R2 L2, 1qt edges will be RD (good) and FH (good): +0+2+2(+0)
        - R2 L2 U F2 B2 L2 D // no good
- 4 more near-miss HTRs
    - (B2 R2 U')
        - After (R2), 1qt edges will be FV (good) and RH (good): +1+0+3(+0)
            - (R2 U R2 F2 R2 U) // no good
    - (F2 R2 U')
        - After (R2), 1qt edges will be FV (good) and RV (good): +1+0+2(+1)
            - (R2 U' R2 L2 D) // no good
    - U2 L2 F2 U'
        - After R2 F2 L2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - R2 F2 L2 U' B2 U // no good
    - U2 R2 B2 D
        - After L2 F2 R2, 1qt edges will be RD (good) and FH (good): +1+3+0(+0)
            - L2 F2 R2 U R2 U // no good

Skeleton #6 based on corner solution U2 R2 D' F2 U D' R2 F2. L=7, 5 spare moves. FD corners on normal, RV corners on inverse.

- U2 B2 L2 U
    - After R2, 1qt edges will be FD (good) and RD (good): +1+0+2(+1)
        - R2 U R2 L2 D' // no good
- 4 more near-miss HTRs
    - (B2 U')
        - After (R2 L2), 1qt edges will be RV (good) and FH (good): +0+2+2(+0)
            - (R2 L2 U R2 L2 B2 D') // no good
    - (L2 F2 D')
        - After (L2 B2 R2), 1qt edges will be RV (good) and FH (good): +1+3+0(+0)
            - (L2 B2 R2 U' R2 U') // no good
    - (R2 B2 U)
        - After (R2 B2 L2), 1qt edges will be RV (good) and FH (good): +1+3+0(+0)
            - (R2 B2 L2 U F2 U') // no good
    - U2 F2 L2 U
        - After R2, 1qt edges will be FD (good) and RH (good): +1+0+3(+0)
            - R2 U' R2 F2 L2 D' // no good

Skeleton #7 based on corner solution U2 R2 D R2 U D B2 U2. L=8, 4 spare moves. RV corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution U2 R2 D B2 U' D R2 U2 B2. L=9, 3 spare moves. DD corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Optimal is 12. Found 12 on skeleton #3.

### 4a1, scramble 4

`R' U' F U' R D2 R2 U F U' F L' F U2 R2 F R2 F2 U2 R2 F B D2 R' U' F`

4a1 6e, goal 12.

Skeleton #1 based on corner solution D' F2 U D. L=4, 8 spare moves. HH corners on normal, HH corners on inverse.

- (U')
    - With no setup, 1qt edges will be RH (good) and FD (bad): +0+5(+3)
        - U' F2 L2 U2 B2 L2 F2 U' // no good
- Linearly: no variants with lower bound small enough.
- 3 more near-miss HTRs
    - (U')
        - After (R2 B2 L2), 1qt edges will be RH (good) and FH (good): +0+3+4(+0)
            - (R2 B2 L2 U' R2 B2 R2 U2 L2 D') // no good
    - (U)
        - After (R2 B2 L2), 1qt edges will be RH (good) and FV (bad): +0+3+1(+3)
            - (R2 B2 L2 U' L2 F2 U) // no good
    - D'
        - With no setup, 1qt edges will be FV (bad) and RD (good): +0+5(+3)
            - (U' L2 F2 R2 F2 B2 U) // no good

Skeleton #2 based on corner solution D B2 U D R2. L=5, 7 spare moves. FD corners on normal, HH corners on inverse.

- On normal: no variants with lower bound small enough.
- On inverse, with the premove D: no variants with lower bound small enough.
- (B2 U')
    - After (R2 B2 L2), 1qt edges will be RH (good) and FH (good): +0+3+3(+0)
        - (R2 B2 L2 U' R2 B2 U2 L2 D) // no good
- 2 more near-miss HTRs
    - (L2 F2 U)
        - After (F2 R2 B2), 1qt edges will be RH (good) and FH (good): +1+3+2(+0)
            - (F2 R2 B2 U R2 U2 L2 U') // no good
    - (R2 B2 D')
        - After (F2 R2 B2), 1qt edges will be RH (good) and FH (good): +1+3+2(+0)
            - (F2 R2 B2 U' F2 U2 B2 U) // no good

Skeleton #3 based on corner solution D' L2 U D' F2 L2 U2. L=6, 6 spare moves. RV corners on normal, HH corners on inverse.

- D'
    - After F2 L2, 1qt edges will be RV (good) and FH (good): +0+1+5(+0)
        - F2 L2 U F2 B2 L2 F2 L2 D // no good
- 3 more near-miss HTRs
    - (U2 F2 R2 D')
        - After (R2 L2), 1qt edges will be RH (good) and FV (bad): +1+2+0(+3)
            - (R2 L2 U L2 U) // no good
    - (U2 R2 D')
        - After (R2 F2 R2), 1qt edges will be RD (bad) and FH (good): +0+3+0(+3)
            - (R2 F2 R2 U' F2 U) // no good
    - D'
        - After (U2 L2), 1qt edges will be RD (good) and FD (good): +0+5(+1)
            - (U2 L2 U L2 F2 R2 F2 B2 U) // no good

Skeleton #4 based on corner solution D R2 U D R2 U2 B2. L=7, 5 spare moves. DD corners on normal, HH corners on inverse.

- On normal: no variants with lower bound small enough.
- On inverse, with the premove D: no variants with lower bound small enough.
- **(R2 U2 F2 D')**
    - After (R2 L2), 1qt edges will be RH (good) and FH (good): +0+2+0(+0)
        - **(R2 L2 U' R2 U' B2 F2) // 11**
    - After (R2 L2), 1qt edges will be RH (good) and FH (good): +0+2+2(+0)
        - (R2 L2 U' F2 B2 L2 D) // no good
- **(U2 F2 U2 R2 D)**
    - After (R2 L2), 1qt edges will be RH (good) and FH (good): +1+2+0(+0)
        - **(R2 L2 U' L2 U' F2 B2) // 12**
- 6 more near-miss HTRs
    - (L2 U2 B2 U')
        - After (R2 L2), 1qt edges will be RH (good) and FH (good): +0+2+2(+0)
            - (R2 L2 U' B2 R2 L2 D) // no good
    - (L2 U2 B2 U)
        - After (R2 F2 B2 R2), 1qt edges will be RH (good) and FH (good): +0+4+0(+0)
            - (R2 F2 B2 R2 U L2 U') // no good
    - (L2 U2 L2 B2 U')
        - After (L2 F2 L2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (L2 F2 L2 U L2 U) // no good
    - (L2 U2 R2 F2 D)
        - After (R2 F2 R2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (R2 F2 R2 U' F2 U) // no good
    - (R2 U2 L2 B2 U)
        - After (L2 F2 L2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (L2 F2 L2 U' R2 U) // no good
    - (R2 U2 R2 F2 D')
        - After (R2 F2 R2), 1qt edges will be RH (good) and FH (good): +1+3+0(+0)
            - (R2 F2 R2 U F2 U) // no good

Skeleton #5 based on corner solution B2 U D' L2 D' B2 U2. L=7, 5 spare moves. FV corners on normal, FD corners on inverse.

- F2 U'
    - After F2 B2, 1qt edges will be FV (good) and RH (good): +0+2+3(+0)
        - F2 B2 U R2 U2 F2 B2 D // no good
- On inverse: no variants with lower bound small enough.
- 1 more near-miss HTR
    - F2 U
        - After F2 R2 L2 F2, 1qt edges will be FV (good) and RH (good): +0+4+0(+0)
            - F2 R2 L2 F2 U' F2 U' // no good

Skeleton #6 based on corner solution R2 U D' F2 U' F2 U2. L=7, 5 spare moves. FV corners on normal, RD corners on inverse.

- R2 U
    - After B2 R2 F2, 1qt edges will be FV (good) and RH (good): +0+3+1(+0)
        - B2 R2 F2 U B2 R2 D' // no good
- 3 more near-miss HTRs
    - (U2 F2 U)
        - After (L2), 1qt edges will be RH (bad) and FD (good): +0+0+2(+3)
            - (L2 U' R2 L2 D') // no good
    - B2 R2 D
        - After L2 B2 R2, 1qt edges will be FV (good) and RH (good): +1+3+0(+0)
            - L2 B2 R2 U L2 U' // no good
    - F2 L2 U'
        - After L2 B2 R2, 1qt edges will be FV (good) and RH (good): +1+3+0(+0)
            - L2 B2 R2 U' F2 U // no good

Skeleton #7 based on corner solution U2 R2 U D' B2 D F2 U2. L=8, 4 spare moves. FV corners on normal, RV corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution U2 F2 U D' L2 U B2 U2. L=8, 4 spare moves. FV corners on normal, FV corners on inverse.

- On normal: no variants with lower bound small enough.
- (U2 L2 F2 U)
    - After (L2), 1qt edges will be FV (good) and RH (good): +1+0+2(+0)
        - (L2 U R2 L2 D') // no good

Optimal is 11. Found 11 on skeleton #4.

### 4a1, scramble 5

`R' U' F R U L U2 L' D2 B' U R2 B R2 F2 U L2 D L2 F2 U2 R' U' F`

4a1 6e, goal 12.

Skeleton #1 based on corner solution U D' L2 D' F2 L2 U2. L=6, 6 spare moves. FV corners on normal, HH corners on inverse.

- U'
    - After R2 F2 R2, 1qt edges will be FH (bad) and RV (good), fr=1: +0+3+1(+2)
        - R2 F2 R2 U' B2 R2 U // no good
- On inverse, with the premove U: no variants with lower bound small enough.
- On inverse, linearly: no variants with lower bound small enough.

Skeleton #2 based on corner solution F2 U' F2 L2 D U. L=5, 7 spare moves. HH corners on normal, FD corners on inverse.

- (U')
    - After R2 F2, 1qt edges will be RD (bad) and FH (good): +1+2(+3)
        - R2 F2 U' F2 U2 B2 U' // no good
- 3 more near-miss HTRs
    - (U')
        - After (F2 B2), 1qt edges will be FD (good) and RV (bad): +0+2+2(+3)
            - (F2 B2 U R2 U2 L2 U) // no good
    - (U)
        - After (F2 U2 R2 B2 U2 F2 L2), 1qt edges will be FD (good) and RH (good): +0+7+0(+0)
            - (F2 U2 R2 B2 U2 F2 L2 U' F2 U') // no good
    - R2 F2 U'
        - After F2 U2 B2, 1qt edges will be RH (good) and FH (good): +1+2+3(+0)
            - F2 U2 B2 U F2 R2 F2 U // no good

Skeleton #3 based on corner solution R2 U D' L2 D F2 U2. L=7, 5 spare moves. FV corners on normal, RD corners on inverse.

- L2 D
    - After L2 F2 R2, 1qt edges will be FV (good) and RD (bad), fr=1: +0+3+0(+2)
        - L2 F2 R2 U R2 U // no good
- **R2 U'**
    - After R2 F2 L2, 1qt edges will be FV (good) and RH (good), fr=1: +0+3+1(+1)
        - **R2 F2 L2 U' L2 F2 D' F2 D2 F2 // 12**
- On inverse: no variants with lower bound small enough.
- 2 more near-miss HTRs
    - F2 R2 U
        - After R2 L2, 1qt edges will be FD (bad) and RH (good), fr=1: +1+2+0(+2)
            - R2 L2 U' B2 U' // no good
    - R2 U'
        - After R2 F2 L2, 1qt edges will be FV (good) and RH (good), fr=1: +0+3+1(+1)
            - R2 F2 L2 U' R2 B2 U // no good

Skeleton #4 based on corner solution F2 U' F2 D U' B2 U2. L=7, 5 spare moves. RV corners on normal, FD corners on inverse.

- No variants with lower bound small enough.

Skeleton #5 based on corner solution F2 U B2 U' D B2 U2 R2. L=8, 4 spare moves. DD corners on normal, FD corners on inverse.

- On normal: no variants with lower bound small enough.
- (B2 U2 L2 U)
    - After (R2 F2 L2), 1qt edges will be FD (good) and RD (good): +0+3+0(+1)
        - (R2 F2 L2 U B2 U') // no good
- **(F2 U2 R2 D)**
    - After (R2 B2 L2), 1qt edges will be FD (good) and RD (good): +0+3+0(+1)
        - **(R2 B2 L2 U L2 U B2 L2) // 12**
- 2 more near-miss HTRs
    - (B2 U2 R2 U')
        - After (F2 R2 B2), 1qt edges will be FD (good) and RH (good): +0+3+1(+0)
            - (F2 R2 B2 U' L2 B2 U) // no good
    - (F2 U2 L2 U')
        - After (L2 B2 R2), 1qt edges will be FD (good) and RH (good): +0+3+1(+0)
            - (L2 B2 R2 U' L2 F2 U') // no good

Skeleton #6 based on corner solution F2 U L2 D U R2 B2. L=6, 6 spare moves. FD corners on normal, FD corners on inverse.

- F2 U
    - After R2, 1qt edges will be FV (bad) and RD (good): +0+0+3(+3)
        - R2 U' L2 B2 L2 U' // no good
- **L2 F2 U'**
    - After F2 R2 L2, 1qt edges will be FD (good) and RH (good): +1+2+2(+0)
        - **F2 R2 L2 U R2 L2 D B2 // 11**
- **(B2 U')**
    - After (F2 B2), 1qt edges will be FD (good) and RD (good): +0+2+2(+1)
        - **(F2 B2 U' F2 B2 R2 D B2 R2) // 11**
- 5 more near-miss HTRs
    - (B2 U')
        - After (F2 B2), 1qt edges will be FD (good) and RD (good): +0+2+0(+1)
            - (F2 B2 U' L2 U') // no good
    - (B2 U)
        - After (L2 B2 L2), 1qt edges will be FH (bad) and RD (good): +0+3+0(+3)
            - (L2 B2 L2 U' L2 U) // no good
    - (L2 B2 U)
        - After (R2 L2), 1qt edges will be FH (bad) and RD (good): +1+2+0(+3)
            - (R2 L2 U B2 U) // no good
    - (R2 F2 D')
        - After (R2 L2), 1qt edges will be FH (bad) and RD (good): +1+2+0(+3)
            - (R2 L2 U' L2 U) // no good
    - L2 F2 U'
        - After F2 R2 L2, 1qt edges will be FD (good) and RH (good): +1+2+2(+0)
            - F2 R2 L2 U' R2 L2 D // no good

Skeleton #7 based on corner solution R2 U2 B2 U D R2 D' F2 U2. L=9, 3 spare moves. FV corners on normal, DD corners on inverse.

- No variants with lower bound small enough.

Skeleton #8 based on corner solution U2 B2 U D R2 D F2 L2 U2. L=8, 4 spare moves. FV corners on normal, FV corners on inverse.

- U2 B2 U'
    - After F2 B2, 1qt edges will be FV (good) and RV (good): +0+2+0(+1)
        - F2 B2 U' R2 U // no good
- 1 more near-miss HTR
    - (U2 L2 F2 D')
        - After (B2), 1qt edges will be FV (good) and RH (good): +1+0+2(+0)
            - (B2 U' R2 L2 D') // no good

Hard to find solutions:

Skeleton #9 based on corner solution F2 U L2 U2 F2 D U' B2. L=8, 4 spare moves. RD corners on normal.

- **F2 U**
    - After R2 U2 F2, 1qt edges will be RD (good) and FD (good): +0+0+3(+1)
        - **R2 U2 F2 U L2 B2 L2 U R2 B2 // 12**
- **F2 U'**
    - After F2 U2 R2, 1qt edges will be RD (good) and FD (good): +0+0+3(+1)
        - **F2 U2 R2 U' L2 B2 L2 U R2 B2 // 12**
    - After F2 U2 B2 L2, 1qt edges will be RD (good) and FH (good): +0+1+3(+0)
        - **F2 U2 B2 L2 U F2 R2 F2 U' L2 // 12**

Optimal is 11. Found 11 on skeleton #6.

### 4a1, scramble 6

`R' U' F D' L U' L F U2 F2 R B2 U2 D2 L2 B R2 F L2 F' D2 R D R' U' F`

4a1 2e, goal 12.

Skeleton #1 based on corner solution U' B2 U D B2 U2. L=6, 6 spare moves. FV corners on normal, HH corners on inverse.

- U
    - After F2, 1qt edges will be FV (good) and RD (bad): +0+0+3(+3)
        - F2 U L2 F2 L2 U' // no good
- 5 more near-miss HTRs
    - (U2 B2 U)
        - After (B2 R2 F2), 1qt edges will be RH (good) and FH (good): +0+3+1(+0)
            - (B2 R2 F2 U' F2 R2 U) // no good
    - (U2 F2 U)
        - After (R2 B2 L2), 1qt edges will be RV (bad) and FH (good): +0+3+0(+3)
            - (R2 B2 L2 U' R2 U) // no good
    - (U2 L2 F2 U')
        - After (L2 B2 R2), 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - (L2 B2 R2 U L2 B2 U) // no good
    - (U2 R2 B2 U)
        - After (F2 R2 B2), 1qt edges will be RH (good) and FH (good): +1+3+1(+0)
            - (F2 R2 B2 U' R2 F2 U) // no good
    - U
        - After (U2 B2), 1qt edges will be FD (good) and RV (bad): +0+3(+3)
            - (U2 B2 U F2 L2 F2 U') // no good

Skeleton #2 based on corner solution U R2 U D R2. L=5, 7 spare moves. RD corners on normal, HH corners on inverse.

- **U'**
    - After L2, 1qt edges will be RH (bad) and FD (good): +0+0+3(+3)
        - **L2 U' F2 L2 F2 U F2 R2 F2 R2 F2 // 12**
        - **L2 U' B2 L2 B2 U F2 L2 B2 L2 B2 // 12**
    - After F2 L2, 1qt edges will be RH (bad) and FH (good): +0+1+3(+3)
        - **F2 L2 U' F2 L2 F2 U B2 R2 B2 R2 // 12**
        - **F2 L2 U' B2 L2 B2 U F2 R2 F2 R2 // 12**
    - After B2 R2, 1qt edges will be RH (bad) and FH (good): +0+1+3(+3)
        - **B2 R2 U R2 B2 R2 U' B2 L2 F2 R2 // 12**
        - **B2 R2 U L2 B2 L2 U' F2 L2 B2 R2 // 12**
    - After L2 F2 R2 F2, 1qt edges will be RD (good) and FD (good): +0+3+3(+1)
        - **L2 F2 R2 F2 U' F2 L2 F2 U R2 F2 // 12**
    - After L2 F2 L2 B2, 1qt edges will be RD (good) and FD (good): +0+3+3(+1)
        - **L2 F2 L2 B2 U L2 B2 L2 U' L2 B2 // 12**
    - After L2 B2 R2 B2, 1qt edges will be RD (good) and FD (good): +0+3+3(+1)
        - **L2 B2 R2 B2 U' B2 L2 B2 U R2 F2 // 12**
    - After L2 B2 L2 F2, 1qt edges will be RD (good) and FD (good): +0+3+3(+1)
        - **L2 B2 L2 F2 U R2 B2 R2 U' L2 B2 // 12**
    - After F2 L2 F2 R2 F2, 1qt edges will be RD (good) and FH (good): +0+4+3(+0)
        - **F2 L2 F2 R2 F2 U' B2 L2 B2 U R2 // 12**
    - After F2 L2 B2 R2 B2, 1qt edges will be RD (good) and FH (good): +0+4+3(+0)
        - **F2 L2 B2 R2 B2 U' F2 L2 F2 U R2 // 12**
    - After B2 R2 F2 L2 B2, 1qt edges will be RD (good) and FH (good): +0+4+3(+0)
        - **B2 R2 F2 L2 B2 U' B2 L2 B2 U R2 // 12**
    - After B2 R2 B2 L2 F2, 1qt edges will be RD (good) and FH (good): +0+4+3(+0)
        - **B2 R2 B2 L2 F2 U' F2 L2 F2 U R2 // 12**
    - After F2 L2 F2 L2 B2, 1qt edges will be RD (good) and FH (good): +0+4+3(+0)
        - F2 L2 F2 L2 B2 U L2 B2 L2 U' // no good
- **U'**
    - After (R2), 1qt edges will be RH (bad) and FD (good): +0+3(+3)
        - **(R2 U' F2 L2 F2 U F2 L2 B2 R2 B2) // 12**
        - **(R2 U' B2 L2 B2 U F2 R2 F2 L2 F2) // 12**
    - After (F2 R2), 1qt edges will be RH (bad) and FH (good): +1+3(+3)
        - **(F2 R2 U' F2 L2 F2 U F2 R2 F2 L2) // 12**
        - **(F2 R2 U' B2 L2 B2 U B2 R2 B2 L2) // 12**
    - After (B2 L2), 1qt edges will be RH (bad) and FH (good): +1+3(+3)
        - **(B2 L2 U R2 B2 R2 U' F2 L2 B2 L2) // 12**
        - **(B2 L2 U L2 B2 L2 U' B2 L2 F2 L2) // 12**
    - After (R2 F2 R2 F2), 1qt edges will be RD (good) and FD (good): +3+3(+1)
        - **(R2 F2 R2 F2 U' B2 L2 B2 U L2 F2) // 12**
    - After (R2 F2 L2 B2), 1qt edges will be RD (good) and FD (good): +3+3(+1)
        - **(R2 F2 L2 B2 U R2 B2 R2 U' R2 B2) // 12**
    - After (R2 B2 R2 B2), 1qt edges will be RD (good) and FD (good): +3+3(+1)
        - **(R2 B2 R2 B2 U' F2 L2 F2 U L2 F2) // 12**
    - After (R2 B2 L2 F2), 1qt edges will be RD (good) and FD (good): +3+3(+1)
        - **(R2 B2 L2 F2 U L2 B2 L2 U' R2 B2) // 12**
    - After (F2 R2 F2 R2 F2), 1qt edges will be RD (good) and FH (good): +4+3(+0)
        - **(F2 R2 F2 R2 F2 U' F2 L2 F2 U L2) // 12**
    - After (F2 R2 B2 R2 B2), 1qt edges will be RD (good) and FH (good): +4+3(+0)
        - **(F2 R2 B2 R2 B2 U' B2 L2 B2 U L2) // 12**
    - After (B2 L2 F2 L2 B2), 1qt edges will be RD (good) and FH (good): +4+3(+0)
        - **(B2 L2 F2 L2 B2 U' F2 L2 F2 U L2) // 12**
    - After (B2 L2 B2 L2 F2), 1qt edges will be RD (good) and FH (good): +4+3(+0)
        - **(B2 L2 B2 L2 F2 U' B2 L2 B2 U L2) // 12**
- **(R2 D')**
    - After (R2 L2), 1qt edges will be RH (good) and FD (bad): +0+2+2(+3)
        - **(R2 L2 U' R2 L2 F2 D' L2 B2 R2) // 12**
- **(B2 R2 D')**
    - After (L2 B2 L2), 1qt edges will be RH (good) and FD (bad): +1+3+0(+3)
        - **(L2 B2 L2 U R2 U' L2 F2 R2) // 12**
- 9 more near-miss HTRs
    - (B2 R2 D')
        - After (F2 R2 L2 F2), 1qt edges will be RH (good) and FH (good): +1+4+0(+0)
            - (F2 R2 L2 F2 U' B2 U) // no good
    - (B2 R2 D)
        - After (F2 B2), 1qt edges will be RH (good) and FH (good): +1+2+3(+0)
            - (F2 B2 U R2 U2 F2 B2 D') // no good
    - (F2 L2 U')
        - After (F2 B2), 1qt edges will be RH (good) and FH (good): +1+2+2(+0)
            - (F2 B2 U' R2 L2 B2 D') // no good
    - (F2 L2 U)
        - After (R2 B2 R2), 1qt edges will be RH (good) and FD (bad): +1+3+0(+3)
            - (R2 B2 R2 U' B2 U) // no good
    - (L2 U')
        - After (B2 L2 B2), 1qt edges will be RV (bad) and FH (good): +0+3+1(+3)
            - (B2 L2 B2 U F2 L2 U') // no good
    - (R2 D')
        - After (R2 L2), 1qt edges will be RH (good) and FD (bad): +0+2+0(+3)
            - (R2 L2 U' B2 U) // no good
    - (R2 D)
        - After (F2 B2 U2 R2 B2 L2), 1qt edges will be RH (good) and FH (good): +0+6+0(+0)
            - (F2 B2 U2 R2 B2 L2 U B2 U') // no good
    - U
        - After R2 F2 L2 U2 F2, 1qt edges will be RD (good) and FH (good): +0+4+3(+0)
            - R2 F2 L2 U2 F2 U' F2 R2 F2 U // no good
    - U'
        - After (F2 R2 F2 L2 B2), 1qt edges will be RD (good) and FH (good): +4+3(+0)
            - (F2 R2 F2 L2 B2 U R2 B2 R2 U') // no good

Skeleton #3 based on corner solution U' B2 U D B2 U2. L=6, 6 spare moves. RV corners on normal, HH corners on inverse.

- U'
    - After R2 B2, 1qt edges will be RH (bad) and FH (good), fr=1: +0+1+3(+2)
        - R2 B2 U L2 F2 R2 D' // no good
- On inverse, linearly: no variants with lower bound small enough and a move left after HTR.
- 1 more near-miss HTR
    - U'
        - After (U2 R2), 1qt edges will be FD (good) and RV (bad), fr=1: +0+3(+3)
            - (U2 R2 U F2 R2 B2 D) // no good

Skeleton #4 based on corner solution U R2 U D R2. L=5, 7 spare moves. FD corners on normal, HH corners on inverse.

- On normal: no variants with lower bound small enough.
- U
    - After (R2 F2), 1qt edges will be RH (bad) and FH (good), fr=1: +1+3(+3)
        - (R2 F2 U' B2 R2 F2 D') // no good
- 3 more near-miss HTRs
    - (F2 U')
        - After (F2 B2), 1qt edges will be RV (bad) and FH (good): +0+2+2(+3)
            - (F2 B2 U F2 U2 F2 U) // no good
    - (R2 B2 D')
        - After (R2 L2), 1qt edges will be RH (good) and FH (good): +1+2+2(+0)
            - (R2 L2 U F2 U2 B2 U') // no good
    - (R2 B2 D)
        - After (R2 U2 R2 U2 L2), 1qt edges will be RH (good) and FH (good): +1+5+0(+0)
            - (R2 U2 R2 U2 L2 U' F2 U) // no good

Skeleton #5 based on corner solution L2 U D' F2 U L2 U2 B2. L=8, 4 spare moves. DD corners on normal, RD corners on inverse.

- R2 U'
    - After F2 B2, 1qt edges will be FD (good) and RV (good): +0+2+2(+0)
        - F2 B2 U R2 L2 F2 D' // no good
- 3 more near-miss HTRs
    - (B2 R2 U2 R2 D)
        - After (L2), 1qt edges will be RD (good) and FH (good): +1+0+2(+0)
            - (L2 U R2 L2 D) // no good
    - (B2 U2 R2 D)
        - After (L2 U2 L2), 1qt edges will be RD (good) and FH (good): +0+2+2(+0)
            - (L2 U2 L2 U' R2 L2 D) // no good
    - R2 U
        - After R2 F2 R2, 1qt edges will be FV (good) and RV (good): +0+3+0(+1)
            - R2 F2 R2 U F2 U // no good

Skeleton #6 based on corner solution B2 U D' R2 D R2 U2 F2. L=8, 4 spare moves. DD corners on normal, FD corners on inverse.

- F2 U
    - After F2 L2 B2, 1qt edges will be FD (good) and RV (good): +0+3+1(+0)
        - F2 L2 B2 U R2 B2 D // no good
- On inverse: no variants with lower bound small enough.

Skeleton #7 based on corner solution U' B2 U2 R2 U D. L=6, 6 spare moves. HH corners on normal, HH corners on inverse.

- **(U')**
    - With no setup, 1qt edges will be RD (bad) and FH (good): +0+2(+3)
        - **U R2 B2 U2 R2 B2 D' B2 L2 F2 // 11**
    - With no setup, 1qt edges will be RD (bad) and FH (good): +0+3(+3)
        - U B2 U2 R2 L2 F2 R2 U // no good
- **U**
    - With no setup, 1qt edges will be FV (good) and RV (good): +0+3(+1)
        - **(U' B2 R2 F2 D F2 L2 D2 B2 R2) // 11**
- 5 more near-miss HTRs
    - (U')
        - After (F2 R2 B2), 1qt edges will be RH (good) and FH (good): +0+3+2(+0)
            - (F2 R2 B2 U L2 F2 U2 R2 F2 U) // no good
    - (U)
        - After (F2 L2 B2), 1qt edges will be RD (bad) and FH (good): +0+3+0(+3)
            - (F2 L2 B2 U R2 U2 F2 D) // no good
    - U
        - After R2 F2 U2 L2 F2, 1qt edges will be RH (good) and FH (good): +0+2+3(+0)
            - R2 F2 U2 L2 F2 U' B2 L2 F2 D' // no good
    - U'
        - After L2 U2 B2, 1qt edges will be RH (good) and FV (bad): +0+0+3(+3)
            - L2 U2 B2 U F2 L2 F2 U' // no good
    - U'
        - With no setup, 1qt edges will be FD (good) and RD (good): +0+3(+1)
            - (U' F2 L2 F2 U') // no good

Skeleton #8 based on corner solution U2 F2 U D' L2 D' R2 U2 F2. L=9, 3 spare moves. DD corners on normal, FV corners on inverse.

- U2 F2 U
    - After R2 L2, 1qt edges will be FV (good) and RD (good): +0+2+0(+0)
        - R2 L2 U' L2 U' // no good
- On inverse: no variants with lower bound small enough.

Optimal is 11. Found 11 on skeleton #7.
