---
layout: thtt_article
title: "Ứng dụng góc định hướng vào việc giải một số bài toán hình học"
slug: "11-ung-dung-goc-dinh-huong-vao-viec-giai-mot-so-bai-toan-hinh-hoc"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Minh Hà (GV ĐHSP Hà Nội)"
issue: 343
month: "01"
year: 2006
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/343/11-ung-dung-goc-dinh-huong-vao-viec-giai-mot-so-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/photos/banner-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

Trong THTT số 339 (9/2005) và 340 (10/2005), tác giả đã giới thiệu khái niệm góc định hướng của hai vectơ, góc định hướng của hai đường thẳng cùng các hệ thức số đo. Bài viết này trình bày một số ứng dụng của góc định hướng giúp lời giải hình học ngắn gọn, không phụ thuộc hình vẽ và tránh phải xét nhiều trường hợp vị trí tương đối. Trong bài, bốn điểm $A, B, C, D$ cùng thuộc một đường tròn được gọi gọn là bốn điểm *đồng viên*.

### Bài toán 1

*Cho tam giác $ABC$. Về phía ngoài dựng các tam giác đều $ABE, ACF$. Gọi $G$ là tâm tam giác $ABE$ và $K$ là trung điểm đoạn $EF$. Chứng minh rằng tam giác $KGC$ vuông và có một góc bằng $60^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/goc-dinh-huong-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 về tam giác đều dựng ngoài">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Không mất tính tổng quát giả sử $(AB, AC)$ là góc dương (h. 1). Lấy điểm $P$ sao cho $K$ là trung điểm $GP$ thì $EGFP$ là hình bình hành nên $GE = PF$. Vì $G$ là tâm tam giác đều $ABE$ nên $GA = GE$, suy ra:

$$GA = PF \qquad (1)$$

Do tam giác $ACF$ đều nên:

$$CA = CF \qquad (2)$$

Mặt khác $(\overrightarrow{FP}, \overrightarrow{FC}) \equiv (\overrightarrow{GE}, \overrightarrow{FC}) \pmod{2\pi}$ (vì $\overrightarrow{FP}$ và $\overrightarrow{GE}$ cùng hướng) nên:

$$(\overrightarrow{FP}, \overrightarrow{FC}) \equiv (\overrightarrow{GE}, \overrightarrow{GA}) + (\overrightarrow{GA}, \overrightarrow{CA}) + (\overrightarrow{CA}, \overrightarrow{CF}) + (\overrightarrow{CF}, \overrightarrow{FC}) \pmod{2\pi}$$

$$\Rightarrow (\overrightarrow{FP}, \overrightarrow{FC}) \equiv -\frac{2\pi}{3} + (\overrightarrow{AG}, \overrightarrow{AC}) - \frac{\pi}{3} + \pi \pmod{2\pi} \Rightarrow (\overrightarrow{FP}, \overrightarrow{FC}) \equiv (\overrightarrow{AG}, \overrightarrow{AC}) \pmod{2\pi}.$$

Suy ra $\widehat{PFC} = \widehat{GAC}$ (3).

Từ (1), (2), (3) suy ra $\triangle CGA = \triangle CPF$. Do đó $CG = CP$ và $\widehat{GCP} = \widehat{ACF} = 60^\circ$, suy ra $\triangle KGC$ vuông tại $K$ và $\widehat{KGC} = 60^\circ$.

### Bài toán 2

*Cho tam giác $ABC$ với các đường phân giác $AA', BB', CC'$. Gọi $M$ là điểm bất kì không thuộc $BC, CA, AB$. Các điểm $X, Y, Z$ lần lượt là điểm đối xứng của $M$ qua $AA', BB', CC'$. Chứng minh rằng $AX, BY, CZ$ đồng quy hoặc đôi một song song.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/goc-dinh-huong-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2 về đối xứng qua ba đường phân giác">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Trước hết nêu một nhận xét (không chứng minh):

*Nhận xét.* Cho ba điểm $A, B, C$ và đường thẳng $\Delta$. Gọi $A', B', C'$ lần lượt là điểm đối xứng của $A, B, C$ qua $\Delta$. Khi đó:

$$(\overrightarrow{AB}, \overrightarrow{AC}) \equiv (\overrightarrow{A'C'}, \overrightarrow{A'B'}) \pmod{2\pi}.$$

Trở lại bài toán 2 (h. 2). Gọi $A_1, B_1, C_1$ là điểm đối xứng của $M$ qua $BC, CA, AB$. Dễ thấy $AB_1 = AM = AC_1$ (1). Mặt khác theo nhận xét trên:

$$(\overrightarrow{AX}, \overrightarrow{AB_1}) \equiv (\overrightarrow{AX}, \overrightarrow{AC}) + (\overrightarrow{AC}, \overrightarrow{AB_1}) \equiv (\overrightarrow{AB}, \overrightarrow{AM}) + (\overrightarrow{AM}, \overrightarrow{AC}) \equiv (\overrightarrow{AB}, \overrightarrow{AC}) \pmod{2\pi}.$$

Tương tự, $(\overrightarrow{AX}, \overrightarrow{AC_1}) \equiv (\overrightarrow{AC}, \overrightarrow{AB}) \pmod{2\pi}$. Suy ra:

$$(\overrightarrow{AX}, \overrightarrow{AB_1}) + (\overrightarrow{AX}, \overrightarrow{AC_1}) \equiv 0 \pmod{2\pi},$$

nên $AX$ là phân giác góc $B_1AC_1$ (2). Từ (1) và (2) suy ra $AX$ là trung trực đoạn $B_1C_1$. Tương tự $BY, CZ$ lần lượt là trung trực các đoạn $C_1A_1, A_1B_1$.

Kết luận: Nếu $A_1, B_1, C_1$ không thẳng hàng thì $AX, BY, CZ$ đồng quy; nếu $A_1, B_1, C_1$ thẳng hàng thì $AX, BY, CZ$ đôi một song song.

### Bài toán 3

*Cho tứ giác $ABCD$ có các cặp cạnh đối không song song nội tiếp đường tròn $(O)$. Gọi $E, F$ lần lượt là giao điểm của $AC$ và $BD$, $AD$ và $BC$. Gọi $I, M, N$ lần lượt là trung điểm của $EF, AB, CD$. Chứng minh rằng:*
a) $\mathcal{P}_{E/(O)} + \mathcal{P}_{F/(O)} = EF^2$;
b) $\triangle IEM \sim \triangle INE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/goc-dinh-huong-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3 về tứ giác nội tiếp và đường thẳng Gauss">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Trước hết nhắc lại nhận xét quen thuộc của nhà toán học Đức K. Gauss (xem chứng minh tại lời giải bài T7/308, THTT số 312, 6/2003):

*Nhận xét.* Cho tứ giác $ABCD$ có các cặp cạnh đối không song song; gọi $E, F, K$ lần lượt là giao điểm của $AC$ và $BD$, $AD$ và $BC$, $AB$ và $CD$. Khi đó:
a) Trung điểm các đoạn $AC, BD, KF$ thẳng hàng.
b) Trung điểm các đoạn $AB, DC, EF$ thẳng hàng.
c) Trung điểm các đoạn $AD, CB, KE$ thẳng hàng.

Trở lại bài toán 3 (h. 3):

a) Gọi $P$ là giao điểm thứ hai của $EF$ với đường tròn ngoại tiếp $\triangle BCE$ ($P \ne E$). Ta có:

$$(PF, PB) \equiv (PE, PB) \equiv (CE, CB) \equiv (CA, CB) \equiv (DA, DB) \equiv (DF, DB) \pmod{\pi}.$$

Suy ra bốn điểm $B, P, D, F$ đồng viên. Do đó:

$$\mathcal{P}_{E/(O)} + \mathcal{P}_{F/(O)} = \overline{EB}\cdot\overline{ED} + \overline{FB}\cdot\overline{FC} = \overline{EF}\cdot\overline{EP} + \overline{FE}\cdot\overline{FP} = \overline{EF}(\overline{EP} - \overline{FP}) = EF^2.$$

b) Theo nhận xét trên, $I, M, N$ thẳng hàng (chú ý $I$ nằm ngoài đoạn $MN$). Hai tam giác $IEM$ và $INE$ có chung góc $MIE$ nên:

$$\triangle IEM \sim \triangle INE \Leftrightarrow IE^2 = IM \cdot IN \Leftrightarrow \overline{IE}^2 = \overline{IM}\cdot\overline{IN}$$

$$\Leftrightarrow \frac{1}{4}FE^2 = \frac{1}{2}(\overrightarrow{FA} + \overrightarrow{EB}) \cdot \frac{1}{2}(\overrightarrow{FD} + \overrightarrow{EC})$$

$$\Leftrightarrow EF^2 = \overrightarrow{FA}\cdot\overrightarrow{FD} + \overrightarrow{FA}\cdot\overrightarrow{EC} + \overrightarrow{EB}\cdot\overrightarrow{FD} + \overrightarrow{EB}\cdot\overrightarrow{EC}$$

$$\Leftrightarrow EF^2 = \overrightarrow{FA}\cdot\overrightarrow{FD} + (\overrightarrow{FE} + \overrightarrow{EA})\cdot\overrightarrow{EC} + \overrightarrow{EB}\cdot\overrightarrow{FD} + \overrightarrow{EB}\cdot\overrightarrow{EC}$$

$$\Leftrightarrow EF^2 = \mathcal{P}_{F/(O)} + \mathcal{P}_{E/(O)} + \overrightarrow{FE}\cdot\overrightarrow{EC} + \overrightarrow{EB}\cdot\overrightarrow{FD} + \overrightarrow{EB}\cdot\overrightarrow{EC}$$

$$\Leftrightarrow 0 = \overrightarrow{FB}\cdot\overrightarrow{EC} + \overrightarrow{EB}\cdot\overrightarrow{FD} \Leftrightarrow 0 = FB \cdot EC \cdot \cos(\overrightarrow{FB}, \overrightarrow{EC}) + EB \cdot FD \cdot \cos(\overrightarrow{EB}, \overrightarrow{FD}) \qquad (1).$$

Nếu $A$ nằm giữa $F$ và $D$, $B$ nằm giữa $F$ và $C$ thì:

$$(\overrightarrow{FB}, \overrightarrow{EC}) \equiv (\overrightarrow{BC}, \overrightarrow{EC}) \equiv (\overrightarrow{BC}, \overrightarrow{AC}) \equiv (\overrightarrow{BD}, \overrightarrow{AD}) \equiv (\overrightarrow{BE}, \overrightarrow{FD}) \equiv (\overrightarrow{BE}, \overrightarrow{EB}) + (\overrightarrow{EB}, \overrightarrow{FD}) \equiv \pi + (\overrightarrow{EB}, \overrightarrow{FD}) \pmod{2\pi} \qquad (2).$$

Tương tự nếu $D$ nằm giữa $F$ và $A$, $C$ nằm giữa $F$ và $B$ ta cũng có (2). Suy ra:

$$\cos(\overrightarrow{FB}, \overrightarrow{EC}) = -\cos(\overrightarrow{EB}, \overrightarrow{FD}) \qquad (3).$$

Mặt khác $\triangle FAB \sim \triangle FCD$ và $\triangle EAB \sim \triangle EDC$ nên:

$$\frac{FB}{FD} = \frac{AB}{CD} = \frac{EB}{EC} \Rightarrow FB \cdot EC = EB \cdot FD \qquad (4).$$

Từ (3) và (4) suy ra (1) đúng, từ đó có đpcm.

### Bài toán 4

*Cho tam giác $ABC$. Gọi $M$ là điểm bất kì và $H, K, L$ lần lượt là hình chiếu của $M$ lên các đường thẳng $BC, CA, AB$. Tìm tập hợp những điểm $M$ sao cho $H, K, L$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/goc-dinh-huong-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đường thẳng Simson của tam giác ABC ứng với điểm M">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Khi $M$ trùng với $A, B, C$ hiển nhiên thỏa mãn. Khi $M$ khác $A, B, C$ (h. 4), $H, K, L$ thẳng hàng khi và chỉ khi:

$$(HK, HL) \equiv 0 \pmod{\pi} \Leftrightarrow (HK, HM) + (HM, HL) \equiv 0 \pmod{\pi} \qquad (1).$$

Vì các bộ bốn điểm $K, M, H, C$ và $L, M, H, B$ đồng viên nên:

$$\begin{cases} (HK, HM) \equiv (CK, CM) \pmod{\pi} \\ (HM, HL) \equiv (BM, BL) \pmod{\pi} \end{cases} \qquad (2).$$

Từ (1) và (2) suy ra $H, K, L$ thẳng hàng $\Leftrightarrow (CK, CM) + (BM, BL) \equiv 0 \pmod{\pi} \Leftrightarrow (CA, CM) + (BM, BA) \equiv 0 \pmod{\pi} \Leftrightarrow (CA, CM) \equiv (BA, BM) \pmod{\pi} \Leftrightarrow M, A, B, C$ đồng viên.

Tóm lại, $H, K, L$ thẳng hàng $\Leftrightarrow M$ thuộc đường tròn ngoại tiếp tam giác $ABC$. Đường thẳng chứa ba điểm $H, K, L$ gọi là *đường thẳng Simson* của tam giác $ABC$ ứng với điểm $M$.

### Bài toán 5

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. $MN$ là một đường kính của $(O)$. Chứng minh rằng: Các đường thẳng Simson của tam giác $ABC$ ứng với hai điểm $M, N$ thì vuông góc với nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/goc-dinh-huong-hinh-5.svg' | relative_url }}" alt="Hình 5 — Hai đường thẳng Simson ứng với hai đầu đường kính MN vuông góc">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải** *(h. 5).* Gọi $X, Y$ là hình chiếu của $M$ lên $AB, BC$ và $Z, T$ là hình chiếu của $N$ lên $AB, BC$. Cần chứng minh $XY \perp ZT$.

Ta có các bộ bốn điểm $M, B, X, Y$ và $N, B, Z, T$ đồng viên. Do đó:

$$(XY, ZT) \equiv (XY, MY) + (MY, NT) + (NT, ZT) \equiv (XB, MB) + 0 + (NB, ZB) \pmod{\pi}.$$

Vì $XB, ZB$ trùng nhau nên:

$$(XY, ZT) \equiv (NB, MB) \equiv \frac{\pi}{2} \pmod{\pi} \quad (\text{vì } MN \text{ là đường kính của } (O)).$$

Suy ra $XY \perp ZT$ (đpcm).

*(Kì sau đăng tiếp)*
