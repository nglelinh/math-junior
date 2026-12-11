---
layout: thtt_article
title: "Góc định hướng của hai đường thẳng"
slug: "09-goc-dinh-huong-cua-hai-duong-thang"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Minh Hà – Nguyễn Việt Hải"
issue: 340
month: "10"
year: 2005
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/340/09-goc-dinh-huong-cua-hai-duong-thang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/photos/banner-tim-hieu-sau-them.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

*NGUYỄN MINH HÀ – NGUYỄN VIỆT HẢI (Hà Nội)*

Góc định hướng của hai vectơ (GĐHVT) đã được xét trong phần trước (THTT số 339 tháng 9/2005). Trong bài này sẽ trình bày về góc định hướng của hai đường thẳng (GĐHĐT), mối liên hệ giữa hai loại góc định hướng và một số hệ thức cơ bản.

## I. Khái niệm góc định hướng của hai đường thẳng

1. Trên mặt phẳng cho hai đường thẳng $m$ và $p$ cắt nhau tại điểm $E$. Lấy các điểm $M, N$ thuộc đường thẳng $m$ và các điểm $P, Q$ thuộc đường thẳng $p$ (các điểm $M, P, E$ phân biệt, h. 1). Khi cho đường thẳng $t$ đi qua điểm $E$ và quay quanh điểm $E$ từ vị trí đường thẳng $m$ đến trùng với đường thẳng $p$ theo một hướng nhất định (dương hoặc âm) thì $t$ quét nên một *góc định hướng của hai đường thẳng $m$ và $p$*, kí hiệu $(m, p)$ hay $(MN, PQ)$, trong đó $m$ là đường thẳng đầu và $p$ là đường thẳng cuối.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/gdhdt-hinh-1.svg' | relative_url }}" alt="Hình 1 — Góc định hướng của hai đường thẳng m và p cắt nhau tại E">
  <figcaption>Hình 1</figcaption>
</figure>

2. Giả sử $\widehat{MEP} = a^\circ$ với $0^\circ \le a^\circ < 180^\circ$, hướng từ $EM$ tới $EP$ là hướng dương ($\operatorname{sđ}(\overrightarrow{EM}, \overrightarrow{EP}) = a^\circ$). Ta có công thức về số đo GĐHĐT:

$$\operatorname{sđ}(MN, PQ) = a^\circ + k \cdot 180^\circ, \qquad \text{hay (theo radian):} \qquad \operatorname{sđ}(MN, PQ) = \alpha + k\pi,$$

trong đó $|k|$ là số lần quay *nửa vòng* từ $EM$ đến $EP$, $k \ge 0$ nếu quay theo hướng dương, $k < 0$ nếu quay theo hướng âm.

3. Đối với hai đường thẳng $m, n$ song song hoặc trùng nhau và một số nguyên $k$, ta quy ước $\operatorname{sđ}(m, n) = k\pi$.
4. Hai GĐHĐT $(m, n)$ và $(u, v)$ gọi là *bằng nhau* khi $\operatorname{sđ}(m, n) = \operatorname{sđ}(u, v)$, kí hiệu $(m, n) = (u, v)$. Quan hệ bằng nhau của các GĐHĐT là một quan hệ tương đương (phản xạ, đối xứng, bắc cầu).

## II. Mối liên hệ giữa các số đo của GĐHĐT và GĐHVT

Từ $\operatorname{sđ}(m, n) = \alpha + k\pi$ suy ra $(m, n) \equiv \alpha \pmod{\pi}$. Nếu $a \equiv b \pmod{2\pi}$ thì $a \equiv b \pmod{\pi}$ (điều ngược lại không chắc đúng).

Với $M, E, N \in m$ và $P, E, Q \in p$ ($EN, EQ$ là tia đối của $EM, EP$) và $(\overrightarrow{EM}, \overrightarrow{EP}) \equiv \alpha \pmod{2\pi}$, khi xét theo môđun $\pi$ ta có:

$$(m, p) \equiv (\overrightarrow{EM}, \overrightarrow{EP}) \equiv (-\overrightarrow{EM}, \overrightarrow{EP}) \equiv (\overrightarrow{EM}, -\overrightarrow{EP}) \equiv (-\overrightarrow{EM}, -\overrightarrow{EP}) \pmod{\pi},$$

suy ra:

$$(MN, PQ) \equiv (\overrightarrow{MN}, \overrightarrow{PQ}) \pmod{\pi}. \qquad (*)$$

Hệ thức này tương đương với việc xảy ra một trong hai đồng dư thức theo môđun $2\pi$:

$$(MN, PQ) \equiv (\overrightarrow{MN}, \overrightarrow{PQ}) \pmod{2\pi} \quad \text{hoặc} \quad (MN, PQ) \equiv (\overrightarrow{MN}, -\overrightarrow{PQ}) \pmod{2\pi}. \qquad (**)$$

## III. Một số hệ thức cơ bản của số đo GĐHĐT

1. Hai đường thẳng $m, n$ trùng nhau hoặc song song khi và chỉ khi $(m, n) \equiv 0 \pmod{\pi}$.
2. **Hai GĐHĐT ngược hướng:** $(m, n) \equiv -(n, m) \pmod{\pi}$.
3. **Hệ thức Sa-lơ về GĐHĐT:** $(m, p) \equiv (m, n) + (n, p) \pmod{\pi}$.
4. **Hiệu của hai GĐHĐT chung đường thẳng đầu:** $(n, p) \equiv (m, p) - (m, n) \pmod{\pi}$.

*(Khi chuyển một số đo GĐHĐT từ vế này sang vế kia của đồng dư thức theo môđun $\pi$, ta đổi dấu của nó.)*

## IV. Một số ứng dụng của GĐHĐT

### 1. Góc nội tiếp và góc ở tâm

Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$ (h. 2). Giữa góc định hướng nội tiếp và góc định hướng ở tâm của các đường thẳng có hệ thức:

$$(OA, OB) \equiv 2(CA, CB) \pmod{\pi}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/gdhdt-hinh-2.svg' | relative_url }}" alt="Hình 2 — Góc nội tiếp và góc ở tâm của các đường thẳng trên đường tròn tâm O">
  <figcaption>Hình 2</figcaption>
</figure>

### 2. Bốn điểm cùng nằm trên một đường tròn

**Định lí.** *Cho tam giác $ABC$. Tập hợp các điểm $M$ thỏa mãn $(MA, MB) \equiv (CA, CB) \pmod{\pi}$ là đường tròn ngoại tiếp tam giác $ABC$ (khi $M \equiv A$ hoặc $B$ ta coi $MA$ hoặc $MB$ là tiếp tuyến của $(O)$).*

*Hướng dẫn chứng minh:*
- **Thuận:** Theo $(**)$, $(MA, MB) \equiv (CA, CB) \pmod{\pi}$ tương đương với $(\overrightarrow{MA}, \overrightarrow{MB}) \equiv (\overrightarrow{CA}, \overrightarrow{CB}) \pmod{2\pi}$ (cung $AB$ chứa $C$) hoặc $(\overrightarrow{MA}, \overrightarrow{MB}) \equiv (\overrightarrow{CA}, -\overrightarrow{CB}) \pmod{2\pi}$ (cung $AB$ không chứa $C$). Do đó $M$ thuộc cả đường tròn $(O)$.
- **Đảo:** Nếu $M \in (O)$ thì theo tính chất GĐHVT, $(\overrightarrow{CA}, \overrightarrow{CB}) \equiv (\overrightarrow{MA}, \overrightarrow{MB}) \pmod{2\pi}$ (nếu $C, M$ cùng phía với $AB$) hoặc $(\overrightarrow{CA}, \overrightarrow{CB}) \equiv (\overrightarrow{MA}, -\overrightarrow{MB}) \pmod{2\pi}$ (nếu $C, M$ khác phía với $AB$). Xét theo môđun $\pi$, cả hai đều cho $(MA, MB) \equiv (CA, CB) \pmod{\pi}$.

**Hệ quả.** *Điều kiện cần và đủ để bốn điểm $A, B, C, D$ phân biệt không thẳng hàng cùng nằm trên một đường tròn là $(CA, CB) \equiv (DA, DB) \pmod{\pi}$.*

### Bài tập

1. Xét các đường thẳng $m, n, u, v$. Chứng minh rằng:
   - a) Nếu $m \parallel u$ và $n \parallel v$ thì $(m, n) \equiv (u, v) \pmod{\pi}$.
   - b) Nếu $m \perp u$ và $n \perp v$ thì $(m, n) \equiv (u, v) \pmod{\pi}$.
2. Cho hai điểm $A, B$ nằm trên đường tròn tâm $O$. Chứng minh rằng: Điểm $M$ thuộc đường tròn tâm $O$ khi và chỉ khi
   $$(MA, MB) \equiv \frac{1}{2}(\overrightarrow{OA}, \overrightarrow{OB}) \pmod{\pi}.$$
