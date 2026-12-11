---
layout: thtt_article
title: "Tính khoảng cách từ một điểm đến mặt phẳng và khoảng cách giữa hai đường thẳng chéo nhau"
slug: "07-tinh-khoang-cach-tu-mot-diem-den-mat-phang-va-giua-hai-duong-thang-cheo-nhau"
section: "Phương pháp giải toán"
author: "Trần Đức Thiện (GV THPT chuyên Hưng Yên)"
issue: 372
month: "06"
year: 2008
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/372/07-tinh-khoang-cach-tu-mot-diem-den-mat-phang-va-giua-hai-duong-thang-cheo-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong SGK Hình học lớp 11 ta đã biết các phương pháp tính khoảng cách từ một điểm đến một mặt phẳng và khoảng cách giữa hai đường thẳng chéo nhau. Có hai bài toán cơ bản sau đây.

## Bài toán 1

*Trong không gian cho điểm $M$ không thuộc mặt phẳng $(\alpha)$, tính khoảng cách $d(M; (\alpha))$ từ $M$ đến mặt phẳng $(\alpha)$.*

**Phương pháp giải:**

- **Cách 1.** Dựng $MH \perp \operatorname{mp}(\alpha)$ tại $H$, rồi tính độ dài đoạn thẳng $MH$. Khi đó $d(M; (\alpha)) = MH$.
- **Cách 2.** Tìm đường thẳng $\Delta$ qua $M$ và $\Delta$ cắt $\operatorname{mp}(\alpha)$ tại $I$, trên $\Delta$ chọn điểm $A$ ($A \ne I; A \ne M$), lúc đó $\dfrac{d(M; (\alpha))}{d(A; (\alpha))} = \dfrac{IM}{IA}$, dẫn đến kết quả:
  $$d(M; (\alpha)) = \frac{IM}{IA}\cdot d(A; (\alpha)).$$

*Chú ý:*
1. Nếu trên $\operatorname{mp}(\alpha)$ ta tìm được đường thẳng $a$ thích hợp nào đó mà $a \perp \operatorname{mp}(\beta)$, với $\operatorname{mp}(\beta)$ chứa $M$ thì ta nên làm theo cách 1.
2. Nếu tìm được một đường thẳng thích hợp đi qua $M$ cắt $\operatorname{mp}(\alpha)$ tại $I$ thì ta nên làm theo cách 2.

## Bài toán 2

*Trong không gian cho hai đường thẳng chéo nhau $a$ và $b$. Tính khoảng cách giữa $a$ và $b$ (kí hiệu $d(a; b)$ là khoảng cách giữa hai đường thẳng $a$ và $b$).*

**Phương pháp giải:**

- **Cách 1.** *(Áp dụng cho trường hợp $a \perp b$).* Dựng mặt phẳng $(\alpha)$ chứa $b$ và $(\alpha) \perp a$ tại $A$. Dựng $AB \perp b$ tại $B$. Khi đó $d(a; b) = AB$.
- **Cách 2.** Dựng $\operatorname{mp}(\alpha)$ chứa $b$ và $\operatorname{mp}(\alpha) \parallel a$, khi đó $d(a; b) = d(a; (\alpha)) = d(M; (\alpha))$ với $M \in a$.
- **Cách 3.** Dựng $\operatorname{mp}(\alpha)$ chứa $a$ và $\operatorname{mp}(\alpha) \parallel b$; dựng $\operatorname{mp}(\beta)$ chứa $b$ và $\operatorname{mp}(\beta) \parallel a$. Khi đó $d(a; b) = d((\alpha); (\beta))$.

## Bài tập áp dụng

### Bài 1

*Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$; $SA \perp \operatorname{mp}(ABCD)$; $SA = a\sqrt{3}$. Gọi $G$ là trọng tâm tam giác $SAB$. Tính khoảng cách từ điểm $G$ đến $\operatorname{mp}(SAC)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/kc-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài 1 tính khoảng cách từ G đến (SAC)">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.**

*Cách 1.* Gọi $O$ là tâm hình vuông $ABCD$. Đường thẳng $BG$ cắt $\operatorname{mp}(SAC)$ tại $F$ (h. 1). Khi đó

$$\frac{d(G; (SAC))}{d(B; (SAC))} = \frac{FG}{FB} = \frac{1}{3}, \text{ mà } \begin{cases} OB \perp SA \\ OB \perp AC \end{cases} \Rightarrow OB \perp \operatorname{mp}(SAC)$$

nên $d(B; (SAC)) = OB = \dfrac{a\sqrt{2}}{2}$. Vậy $d(G; (SAC)) = \dfrac{1}{3}\cdot\dfrac{a\sqrt{2}}{2} = \dfrac{a\sqrt{2}}{6}$.

*Cách 2.* Dựng đường thẳng đi qua $G$ và song song với $SA$, cắt $AB$ tại $N$ khi đó $d(G; (SAC)) = d(GN; (SAC)) = d(N; (SAC))$. Dựng $NH \perp AC$ tại $H$, ta có $NH \perp \operatorname{mp}(SAC)$, suy ra $d(N; (SAC)) = NH$. Mà $\dfrac{NH}{OB} = \dfrac{AN}{AB} = \dfrac{FG}{FB} = \dfrac{1}{3}$ nên $NH = \dfrac{1}{3}OB = \dfrac{a\sqrt{2}}{6}$. Vậy $d(G; (SAC)) = \dfrac{a\sqrt{2}}{6}$. $\square$

### Bài 2

*Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thoi tâm $O$, cạnh $a$, $\widehat{BAD} = 60^\circ$, $SO \perp \operatorname{mp}(ABCD)$ và $SO = \dfrac{3a}{4}$.*
*a) Tính khoảng cách từ $O$ và từ $A$ đến $\operatorname{mp}(SBC)$.*
*b) Tính khoảng cách giữa $AD$ và $SB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/kc-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài 2 hình chóp đáy hình thoi S.ABCD">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.**

a) Dựng $OI \perp BC$ tại $I$ (h. 2). Nhận thấy $BC \perp \operatorname{mp}(SOI)$. Dựng $OH \perp SI$ tại $H$, lúc đó do $\begin{cases} OH \perp SI \\ OH \perp BC \end{cases}$ nên $OH \perp \operatorname{mp}(SBC)$. Vậy $d(O; (SBC)) = OH$.

Từ giả thiết, ta thấy $OI = \dfrac{OC}{2} = \dfrac{a\sqrt{3}}{4}$. Kéo dài $OI$ cắt $AD$ tại $J$, lúc đó $IJ \perp AD$ và $IJ = 2OI = \dfrac{a\sqrt{3}}{2}$. Ta thấy $\triangle ISJ$ đều, dựng $JL \perp SI$ tại $L$ thì $JL \perp \operatorname{mp}(SBC)$ và $JL = SO = \dfrac{3a}{4}$.

Vì $AD \parallel \operatorname{mp}(SBC)$ nên $d(A; (SBC)) = d(J; (SBC)) = JL = \dfrac{3a}{4}$. Lại có $OH = \dfrac{1}{2}JL = \dfrac{3a}{8}$, suy ra $d(O; (SBC)) = \dfrac{3a}{8}$ và $d(A; (SBC)) = \dfrac{3a}{4}$.

b) Do $AD \parallel \operatorname{mp}(SBC)$ suy ra $d(AD; SB) = d(AD; (SBC)) = JL = \dfrac{3a}{4}$. $\square$

### Bài 3

*Cho lăng trụ $ABC.A'B'C'$ có các mặt bên đều là hình vuông cạnh $a$. Gọi $D, E, F$ lần lượt là trung điểm các cạnh $BC, A'C', C'B'$. Tính khoảng cách giữa các cặp đường thẳng sau:*
*a) $DE$ và $AB'$;*
*b) $A'B$ và $B'C'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/kc-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài 3a tính khoảng cách giữa DE và AB'">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.**

a) (h. 3). Ta thấy $DF$ cắt $B'C$ tại $K$ là trung điểm của mỗi đường. Gọi $E'$ là trung điểm $AC$ thì $E'K \parallel AB'$, mà $B'C$ cắt $\operatorname{mp}(DFEE')$ tại $K$ và $AB' \parallel \operatorname{mp}(DFEE')$, suy ra

$$d(AB'; DE) = d(AB'; (DFEE')) = d(B'; (DFEE')) = d(C; (DFEE')).$$

Lấy $M'$ là trung điểm $DE'$ và $CM'$ cắt $AB$ tại $M$. Ta có $d(C; (DFEE')) = CM' = \dfrac{1}{2}CM = \dfrac{a\sqrt{3}}{4}$. Vậy $d(AB'; DE) = \dfrac{a\sqrt{3}}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/kc-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài 3b tính khoảng cách giữa A'B và B'C'">
  <figcaption>Hình 4</figcaption>
</figure>

b) (h. 4). Vì $B'C' \parallel \operatorname{mp}(BA'C)$ và $A'B$ thuộc $\operatorname{mp}(BA'C)$ nên

$$d(A'B; B'C') = d(B'C'; (BA'C)) = d(F; (BA'C)).$$

Dựng $FH \perp A'D$ tại $H$ thì $FH$ vuông góc với mặt phẳng $(A'BC)$, do đó $d(F; (BA'C)) = FH$.

Mà $\dfrac{1}{FH^2} = \dfrac{1}{A'F^2} + \dfrac{1}{FD^2} = \dfrac{7}{3a^2}$, nên $FH^2 = \dfrac{3a^2}{7}$, suy ra $FH = \dfrac{a\sqrt{21}}{7}$. Vậy $d(A'B; B'C') = \dfrac{a\sqrt{21}}{7}$. $\square$

## Các bài tập tự giải

- **Bài 1.** Cho lăng trụ đứng $ABC.A'B'C'$ và $AA' = 1$; đáy $ABC$ là tam giác vuông tại $A$ có $BC = 2; AB = \sqrt{3}$.
  a) Tính khoảng cách từ $A$ đến mặt phẳng $(BCC'B')$.
  b) Tính khoảng cách từ $A$ đến mặt phẳng $(A'BC)$.
- **Bài 2.** Cho hình vuông $ABCD$ cạnh $a$; $I$ là trung điểm cạnh $AB$. Dựng $SI \perp \operatorname{mp}(ABCD)$ và $SI = \dfrac{\sqrt{3}}{2}$. Gọi $M, N, P$ lần lượt là trung điểm của các cạnh $BC, SD, SB$. Tính khoảng cách giữa các cặp đường thẳng $NP$ và $AC$; $MN$ và $AP$.
- **Bài 3.** Cho hai tia $Ax$ và $By$ chéo nhau, góc giữa $Ax$ và $By$ bằng $60^\circ$ và $AB = a$ là đoạn vuông góc chung của chúng. Trên $By$ lấy điểm $C$ sao cho $BC = a$. Gọi $D$ là hình chiếu vuông góc của $C$ trên $Ax$.
  a) Tính khoảng cách từ $C$ đến $\operatorname{mp}(ABD)$;
  b) Tính khoảng cách giữa $AC$ và $BD$.
- **Bài 4.** Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình thoi tâm $O$, $SO \perp \operatorname{mp}(ABCD)$; $AC = 4; BD = 2; SO = \sqrt{3}$. Gọi $M$ là trung điểm của $SC$. Tính:
  a) Tính khoảng cách từ $A$ đến $\operatorname{mp}(SBC)$;
  b) Tính khoảng cách giữa $SA$ và $BM$.
