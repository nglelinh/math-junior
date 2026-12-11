---
layout: thtt_article
title: "Góc định hướng"
slug: "09-goc-dinh-huong"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Minh Hà – Nguyễn Việt Hải"
issue: 339
month: "09"
year: 2005
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/339/09-goc-dinh-huong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/photos/banner-tim-hieu-sau-them.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

*NGUYỄN MINH HÀ – NGUYỄN VIỆT HẢI (Hà Nội)*

Góc định hướng trên mặt phẳng là một khái niệm tinh tế mà sách giáo khoa toán phổ thông chưa trình bày đầy đủ. Tương tự như đoạn thẳng gắn với độ dài và hướng tạo nên vectơ, góc gắn với độ lớn và hướng tạo nên góc định hướng (GĐH). Bài viết này giới thiệu khái niệm góc định hướng cùng một số hệ thức cơ bản giúp giải nhiều bài toán hình học về góc một cách gọn gàng.

## I. Khái niệm góc định hướng

### a) Góc định hướng của hai vectơ chung gốc

1. Cho hai vectơ chung gốc $\overrightarrow{EA}, \overrightarrow{EB}$ (đều khác vectơ-không). Trong mặt phẳng $(EAB)$, cho tia $Ex$ quay quanh điểm $E$ theo một hướng nhất định từ tia $EA$ đến tia $EB$, ta nói tia $Ex$ quét một *góc định hướng*, kí hiệu là $(\overrightarrow{EA}, \overrightarrow{EB})$, với $\overrightarrow{EA}$ là *vectơ đầu* (hoặc *vectơ gốc*), $\overrightarrow{EB}$ là *vectơ cuối* (hoặc *vectơ ngọn*).

Như vậy góc định hướng của vectơ $\overrightarrow{EA}$ và vectơ $\overrightarrow{EB}$ chính là *góc lượng giác* của tia $EA$ và tia $EB$ (xem SGK Đại số và Giải tích 11).

2. Thông thường, người ta quy ước hướng quay của tia $Ex$ nói trên quanh điểm $E$ là *dương* nếu ngược chiều kim đồng hồ, và là *âm* nếu cùng chiều kim đồng hồ.

3. Khi xác định GĐH ở trên ta không quan tâm đến độ dài vectơ nên để thuận tiện ta có thể xét các vectơ $\overrightarrow{EA}$ và $\overrightarrow{EB}$ có độ dài bằng nhau: $|\overrightarrow{EA}| = |\overrightarrow{EB}| = r$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/gdh-hinh-1.svg' | relative_url }}" alt="Hình 1 — Góc định hướng của hai vectơ chung gốc E và các vectơ tự do MN, PQ, ST">
  <figcaption>Hình 1</figcaption>
</figure>

Khi cho điểm $X$ chuyển động trên đường tròn tâm $E$, bán kính $r = EA = EB$ từ điểm $A$ đến điểm $B$ và quay $|k|$ vòng theo một hướng xác định thì điểm $X$ vẽ nên một *cung định hướng*, kí hiệu là $\overset{\curvearrowright}{AB}$, trong đó $k \ge 0$ nếu quay theo hướng dương và $k < 0$ nếu quay theo hướng âm.

Ta có công thức về số đo cung định hướng:

$$\operatorname{sđ}\overset{\curvearrowright}{AB} = a^\circ + k \cdot 360^\circ$$

với $k$ là số nguyên và $\widehat{AEB} = a^\circ$. Nếu sử dụng số đo radian với $a \cdot 180^\circ = \alpha \cdot \pi$ thì

$$\operatorname{sđ}\overset{\curvearrowright}{AB} = \alpha + k \cdot 2\pi.$$

4. Ta gọi số đo GĐH $(\overrightarrow{EA}, \overrightarrow{EB})$ là

$$\operatorname{sđ}(\overrightarrow{EA}, \overrightarrow{EB}) = a^\circ + k \cdot 360^\circ$$

trong đó $a^\circ = \widehat{AEB}$ ($0^\circ \le a^\circ < 360^\circ$), $|k|$ là số vòng quay của tia $Ex$ từ tia đầu $EA$ đến tia cuối $EB$, $k \ge 0$ nếu quay theo hướng dương, $k < 0$ nếu quay theo hướng âm. Nếu dùng đơn vị đo radian ta có

$$\operatorname{sđ}(\overrightarrow{EA}, \overrightarrow{EB}) = \alpha + k \cdot 2\pi.$$

Mỗi GĐH $(\overrightarrow{EA}, \overrightarrow{EB})$ được xác định bởi vectơ đầu $\overrightarrow{EA}$, vectơ cuối $\overrightarrow{EB}$ (do đó $a^\circ = \widehat{AEB}$ xác định) và một số nguyên $k$. Chẳng hạn $\operatorname{sđ}(\overrightarrow{EA}, \overrightarrow{EB}) = 30^\circ + 2 \cdot 360^\circ = 750^\circ = -330^\circ + 3 \cdot 360^\circ = 1110^\circ - 1 \cdot 360^\circ$ (ở đây $k = 2$).

### b) Góc định hướng của hai vectơ không chung gốc

1. Cho hai vectơ $\overrightarrow{MN}, \overrightarrow{PQ}$ (đều khác vectơ-không) nằm trên cùng một mặt phẳng. Từ một điểm (gọi là *điểm gốc*) $E$ nào đó trên mặt phẳng ấy dựng các vectơ $\overrightarrow{EA} = \overrightarrow{MN}$ và $\overrightarrow{EB} = \overrightarrow{PQ}$ (h. 2). Với mỗi *vectơ đầu* $\overrightarrow{MN}$, *vectơ cuối* $\overrightarrow{PQ}$ và số nguyên $k$, ta xác định một góc định hướng, kí hiệu là $(\overrightarrow{MN}, \overrightarrow{PQ})$, với $\operatorname{sđ}(\overrightarrow{MN}, \overrightarrow{PQ}) = \operatorname{sđ}(\overrightarrow{EA}, \overrightarrow{EB}) = a^\circ + k \cdot 360^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/gdh-hinh-2.svg' | relative_url }}" alt="Hình 2 — Góc định hướng của hai vectơ không chung gốc MN, PQ">
  <figcaption>Hình 2</figcaption>
</figure>

2. Cách xác định GĐH $(\overrightarrow{MN}, \overrightarrow{PQ})$ như trên không phụ thuộc vào vị trí điểm gốc $E$. Thực vậy, giả sử với hai điểm gốc $E$ và $F$ ta dựng $\overrightarrow{EA} = \overrightarrow{MN} = \overrightarrow{FC}$ và $\overrightarrow{EB} = \overrightarrow{PQ} = \overrightarrow{FD}$ (h. 2) thì $\widehat{AEB} = \widehat{CFD}$ (hai góc có cạnh tương ứng song song cùng hướng), đồng thời số vòng quay $k$ là như nhau nên $\operatorname{sđ}(\overrightarrow{EA}, \overrightarrow{EB}) = \operatorname{sđ}(\overrightarrow{FC}, \overrightarrow{FD})$.

Hai góc định hướng $(\overrightarrow{AB}, \overrightarrow{CD})$ và $(\overrightarrow{MN}, \overrightarrow{PQ})$ gọi là *bằng nhau* khi $\operatorname{sđ}(\overrightarrow{AB}, \overrightarrow{CD}) = \operatorname{sđ}(\overrightarrow{MN}, \overrightarrow{PQ})$, kí hiệu $(\overrightarrow{AB}, \overrightarrow{CD}) = (\overrightarrow{MN}, \overrightarrow{PQ})$. Quan hệ bằng nhau của các GĐH có các tính chất phản xạ, đối xứng, bắc cầu (là một quan hệ tương đương).

## II. Các hệ thức cơ bản về số đo góc định hướng

Người ta thường xét số đo GĐH theo môđun $2\pi$ để không phải quan tâm đến số $k$. Dưới đây là một số **hệ thức cơ bản** đối với các GĐH chung gốc và không chung gốc, trong đó $\overrightarrow{MN} = \overrightarrow{EA}$, $\overrightarrow{PQ} = \overrightarrow{EB}$ và $\overrightarrow{ST} = \overrightarrow{EC}$ (h. 1). Chú ý rằng $\overrightarrow{XY} = -\overrightarrow{YX}$.

1. **Góc không:** $(\overrightarrow{EA}, \overrightarrow{EA}) \equiv 0 \pmod{2\pi}$.
2. **Góc bẹt:** $(\overrightarrow{EA}, -\overrightarrow{EA}) \equiv \pi \pmod{2\pi}$.
3. **Hai góc ngược hướng:**
   $$(\overrightarrow{EA}, \overrightarrow{EB}) \equiv -(\overrightarrow{EB}, \overrightarrow{EA}) \pmod{2\pi}, \qquad (\overrightarrow{MN}, \overrightarrow{PQ}) \equiv -(\overrightarrow{PQ}, \overrightarrow{MN}) \pmod{2\pi}.$$
4. **Hệ thức Sa-lơ:**
   $$(\overrightarrow{EA}, \overrightarrow{EB}) \equiv (\overrightarrow{EA}, \overrightarrow{EC}) + (\overrightarrow{EC}, \overrightarrow{EB}) \pmod{2\pi},$$
   $$(\overrightarrow{MN}, \overrightarrow{PQ}) \equiv (\overrightarrow{MN}, \overrightarrow{ST}) + (\overrightarrow{ST}, \overrightarrow{PQ}) \pmod{2\pi}.$$
5. **Hai góc ngược hướng bù nhau hoặc hai GĐH có cạnh tương ứng song song bù nhau:**
   $$(\overrightarrow{EA}, \overrightarrow{EB}) \equiv \pi + (-\overrightarrow{EA}, \overrightarrow{EB}) \pmod{2\pi}, \qquad (\overrightarrow{MN}, \overrightarrow{PQ}) \equiv \pi + (-\overrightarrow{MN}, \overrightarrow{PQ}) \pmod{2\pi},$$
   $$(\overrightarrow{EA}, \overrightarrow{EB}) \equiv \pi + (\overrightarrow{EA}, -\overrightarrow{EB}) \pmod{2\pi}, \qquad (\overrightarrow{MN}, \overrightarrow{PQ}) \equiv \pi + (\overrightarrow{MN}, -\overrightarrow{PQ}) \pmod{2\pi}.$$
6. **Hai GĐH đối đỉnh:**
   $$(\overrightarrow{EA}, \overrightarrow{EB}) \equiv (-\overrightarrow{EA}, -\overrightarrow{EB}) \pmod{2\pi}, \qquad (\overrightarrow{MN}, \overrightarrow{PQ}) \equiv (-\overrightarrow{MN}, -\overrightarrow{PQ}) \pmod{2\pi}.$$
7. **Hiệu hai GĐH chung tia đầu:**
   $$(\overrightarrow{EA}, \overrightarrow{EB}) \equiv (\overrightarrow{EC}, \overrightarrow{EB}) - (\overrightarrow{EC}, \overrightarrow{EA}) \pmod{2\pi},$$
   $$(\overrightarrow{MN}, \overrightarrow{PQ}) \equiv (\overrightarrow{ST}, \overrightarrow{PQ}) - (\overrightarrow{ST}, \overrightarrow{MN}) \pmod{2\pi}.$$

Chứng minh $(7)$ từ $(4)$ và $(3)$:

$$(\overrightarrow{MN}, \overrightarrow{PQ}) \equiv (\overrightarrow{MN}, \overrightarrow{ST}) + (\overrightarrow{ST}, \overrightarrow{PQ}) \equiv -(\overrightarrow{ST}, \overrightarrow{MN}) + (\overrightarrow{ST}, \overrightarrow{PQ}) \pmod{2\pi}.$$

Quy tắc chuyển vế: Khi chuyển một (số đo) góc định hướng từ vế này sang vế kia của đồng dư thức theo môđun $2\pi$, ta phải đổi dấu của nó.

## III. Một số ứng dụng của góc định hướng

### 1. Tổng các góc trong một tam giác

Từ $(\overrightarrow{AB}, \overrightarrow{AB}) \equiv 0 \pmod{2\pi}$, sử dụng hai lần hệ thức Sa-lơ $(4)$ được

$$(\overrightarrow{AB}, \overrightarrow{AC}) + (\overrightarrow{AC}, \overrightarrow{CB}) + (\overrightarrow{CB}, \overrightarrow{AB}) \equiv 0 \pmod{2\pi}.$$

Sử dụng các hệ thức $(3)$ và $(6)$ được

$$(\overrightarrow{AB}, \overrightarrow{AC}) + \pi + (-\overrightarrow{AC}, \overrightarrow{CB}) + (-\overrightarrow{CB}, -\overrightarrow{AB}) \equiv 0 \pmod{2\pi},$$

hay

$$(\overrightarrow{AB}, \overrightarrow{AC}) + (\overrightarrow{BC}, \overrightarrow{BA}) + (\overrightarrow{CA}, \overrightarrow{CB}) \equiv \pi \pmod{2\pi}. \qquad (8)$$

*Phát biểu:* Tổng ba góc cùng hướng trong một tam giác bằng $\pi$ (theo môđun $2\pi$).

### 2. Góc ngoài của một tam giác

Từ hệ thức $(8)$, chuyển vế và sử dụng các hệ thức $(3), (6)$ và $(5)$ được

$$(\overrightarrow{AB}, \overrightarrow{AC}) + (\overrightarrow{BC}, \overrightarrow{BA}) \equiv \pi - (\overrightarrow{CA}, \overrightarrow{CB}) \equiv \pi + (-\overrightarrow{CB}, -\overrightarrow{CA}) \pmod{2\pi},$$

hay

$$(\overrightarrow{AB}, \overrightarrow{AC}) + (\overrightarrow{BC}, \overrightarrow{BA}) \equiv (\overrightarrow{CB}, -\overrightarrow{CA}) \pmod{2\pi}. \qquad (9)$$

Vì $(\overrightarrow{CA}, \overrightarrow{CB}) + (\overrightarrow{CB}, -\overrightarrow{CA}) \equiv (\overrightarrow{CA}, -\overrightarrow{CA}) \equiv \pi \pmod{2\pi}$, ta gọi GĐH $(\overrightarrow{CB}, -\overrightarrow{CA}) = (-\overrightarrow{CB}, \overrightarrow{CA})$ là góc ngoài của góc trong định hướng $(\overrightarrow{CA}, \overrightarrow{CB})$ của $\triangle ABC$.

*Phát biểu:* Tổng hai góc trong cùng hướng của một tam giác bằng góc ngoài cùng hướng ở đỉnh thứ ba (theo môđun $2\pi$).

### 3. Góc nội tiếp và góc ở tâm

Giả sử tam giác $ABC$ nội tiếp đường tròn tâm $O$ (h. 3). Giữa GĐH nội tiếp và GĐH ở tâm cùng chắn dây $AB$ có hệ thức:

$$(\overrightarrow{OA}, \overrightarrow{OB}) \equiv 2(\overrightarrow{CA}, \overrightarrow{CB}) \pmod{2\pi}. \qquad (10)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/gdh-hinh-3.svg' | relative_url }}" alt="Hình 3 — Góc nội tiếp và góc ở tâm trong đường tròn tâm O">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh.** Theo hệ thức Sa-lơ $(4)$ có

$$\begin{aligned}
(\overrightarrow{OA}, \overrightarrow{OB}) &\equiv (\overrightarrow{OA}, \overrightarrow{AC}) + (\overrightarrow{AC}, \overrightarrow{BC}) + (\overrightarrow{BC}, \overrightarrow{OB}) \\
&\equiv \pi + (\overrightarrow{AO}, \overrightarrow{AC}) + (-\overrightarrow{AC}, -\overrightarrow{BC}) + \pi + (\overrightarrow{BC}, \overrightarrow{BO}) \quad \text{(theo (5) và (6))} \\
&\equiv (\overrightarrow{CA}, \overrightarrow{CB}) + (\overrightarrow{CA}, \overrightarrow{CO}) + (\overrightarrow{CO}, \overrightarrow{CB}) \quad \text{(do } \triangle OAC, \triangle OBC \text{ cân tại } O\text{)} \\
&\equiv (\overrightarrow{CA}, \overrightarrow{CB}) + (\overrightarrow{CA}, \overrightarrow{CB}) \equiv 2(\overrightarrow{CA}, \overrightarrow{CB}) \pmod{2\pi}.
\end{aligned}$$

Sử dụng các hệ thức $(6), (5)$ thì $(10)$ có thể viết dưới các dạng khác:

$$(\overrightarrow{OA}, \overrightarrow{OB}) \equiv 2(\overrightarrow{CA}, \overrightarrow{CB}) \equiv 2(-\overrightarrow{CA}, -\overrightarrow{CB}) \pmod{2\pi},$$

$$(\overrightarrow{OA}, \overrightarrow{OB}) \equiv 2(\pi + (-\overrightarrow{CA}, \overrightarrow{CB})) \equiv 2(-\overrightarrow{CA}, \overrightarrow{CB}) \pmod{2\pi}, \qquad (11)$$

hoặc tương tự

$$(\overrightarrow{OA}, \overrightarrow{OB}) \equiv 2(\overrightarrow{DA}, \overrightarrow{DB}) \equiv 2(\pi + (\overrightarrow{DA}, -\overrightarrow{DB})) \equiv 2(\overrightarrow{DA}, -\overrightarrow{DB}) \pmod{2\pi}. \qquad (12)$$

*(Các bạn hãy viết các hệ thức $(10), (11), (12)$ khi thay $-\overrightarrow{CA}, -\overrightarrow{CB}, -\overrightarrow{DB}$ bởi $\overrightarrow{CA_1}, \overrightarrow{CB_1}, \overrightarrow{DB_2}$ tương ứng ở hình 3.)*

Chú ý rằng hệ thức $(10)$ đúng với mọi điểm $C \ne A, B$ nằm trên đường tròn đi qua $A, B$, trong khi với góc không định hướng ta phải phân biệt $\widehat{AOB} = 2\widehat{ACB}$ (khi $C, O$ cùng phía đối với $AB$) và $\widehat{AOB} = 2(\pi - \widehat{ADB})$ (khi $D, O$ khác phía đối với $AB$).

### 4. Bốn điểm cùng nằm trên một đường tròn

Giả sử bốn điểm phân biệt $A, B, C, D$ cùng nằm trên đường tròn tâm $O$ (h. 3).

- a) Khi $C$ và $D$ nằm cùng phía đối với đường thẳng $AB$ thì $(\overrightarrow{CA}, \overrightarrow{CB}) \equiv (\overrightarrow{DA}, \overrightarrow{DB}) \pmod{2\pi}$.
- b) Khi $C$ và $D$ nằm khác phía đối với đường thẳng $AB$ thì $(\overrightarrow{CA}, \overrightarrow{CB}) \equiv (\overrightarrow{DA}, -\overrightarrow{DB}) \pmod{2\pi}$.

**Chứng minh.** Theo $(10)$ có $2(\overrightarrow{CA}, \overrightarrow{CB}) \equiv (\overrightarrow{OA}, \overrightarrow{OB}) \equiv 2(\overrightarrow{DA}, \overrightarrow{DB}) \pmod{2\pi}$, hay $2\left[(\overrightarrow{CA}, \overrightarrow{CB}) - (\overrightarrow{DA}, \overrightarrow{DB})\right] \equiv 0 \pmod{2\pi}$.

Xảy ra hai trường hợp:

- a) $(\overrightarrow{CA}, \overrightarrow{CB}) \equiv (\overrightarrow{DA}, \overrightarrow{DB}) \pmod{2\pi}$;
- b) $(\overrightarrow{CA}, \overrightarrow{CB}) - (\overrightarrow{DA}, \overrightarrow{DB}) \equiv \pi \pmod{2\pi}$, mà $\pi + (\overrightarrow{DA}, \overrightarrow{DB}) \equiv (\overrightarrow{DA}, -\overrightarrow{DB}) \pmod{2\pi}$ nên $(\overrightarrow{CA}, \overrightarrow{CB}) \equiv (\overrightarrow{DA}, -\overrightarrow{DB}) \pmod{2\pi}$.

Xét hai GĐH có số đo trong $(-\pi, \pi)$, nếu $C, D$ cùng phía với $AB$ thì hai GĐH cùng hướng nên xảy ra (a); nếu $C, D$ khác phía với $AB$ thì chúng ngược hướng nên xảy ra (b).

### 5. Cung chứa góc

Cho tam giác $ABC$. Từ các hệ thức về bốn điểm đồng viên suy ra: *Tập hợp điểm $M$ sao cho $(\overrightarrow{MA}, \overrightarrow{MB}) \equiv (\overrightarrow{CA}, \overrightarrow{CB}) \pmod{2\pi}$ là cung tròn đi qua điểm $C$ và chắn dây $AB$.*

Trên hình 3, tập hợp điểm $M$ thỏa mãn $(\overrightarrow{MA}, \overrightarrow{MB}) \equiv (\overrightarrow{CA}, \overrightarrow{CB}) \equiv \alpha \pmod{2\pi}$ là cung tròn $\widehat{ACB}$, còn tập hợp điểm $N$ thỏa mãn $(\overrightarrow{NA}, \overrightarrow{NB}) \equiv (\overrightarrow{DA}, \overrightarrow{DB}) \equiv -\pi + \alpha \pmod{2\pi}$ là cung tròn $\widehat{ADB}$.

### Bài tập

- **Bài 1.** Chứng minh các hệ thức sau của GĐH:
  - a) $(\overrightarrow{EA}, -\overrightarrow{EB}) \equiv (-\overrightarrow{EA}, \overrightarrow{EB}) \pmod{2\pi}$; $(\overrightarrow{MN}, -\overrightarrow{PQ}) \equiv (-\overrightarrow{MN}, \overrightarrow{PQ}) \pmod{2\pi}$.
  - b) $(-\overrightarrow{EA}, \overrightarrow{EB}) \equiv \pi - (\overrightarrow{EB}, \overrightarrow{EA}) \pmod{2\pi}$; $(-\overrightarrow{MN}, \overrightarrow{PQ}) \equiv \pi - (\overrightarrow{PQ}, \overrightarrow{MN}) \pmod{2\pi}$.
  - c) $(\overrightarrow{EA}, \overrightarrow{EB}) \equiv \pi - (-\overrightarrow{EB}, \overrightarrow{EA}) \pmod{2\pi}$; $(\overrightarrow{MN}, \overrightarrow{PQ}) \equiv \pi - (-\overrightarrow{PQ}, \overrightarrow{MN}) \pmod{2\pi}$.
- **Bài 2.** Trong $\triangle ABC$ cân ở $A$ có hệ thức $(\overrightarrow{BC}, \overrightarrow{BA}) \equiv (\overrightarrow{CA}, \overrightarrow{CB}) \pmod{2\pi}$.
- **Bài 3.** Cho bốn điểm $A, B, C, D$ cùng nằm trên một đường tròn tâm $O$. Chứng minh rằng:
  - a) $(\overrightarrow{CA}, \overrightarrow{CB}) + (\overrightarrow{DA}, \overrightarrow{DB}) \equiv (\overrightarrow{OA}, \overrightarrow{OB})$.
  - b) $(\overrightarrow{AB}, \overrightarrow{CD}) + (\overrightarrow{DC}, \overrightarrow{DA}) \equiv (\overrightarrow{AB}, \overrightarrow{AD})$.
- **Bài 4.** Chứng minh rằng tổng các góc trong cùng hướng của một đa giác lồi $n$ đỉnh đồng dư với $\pi$ nếu $n$ lẻ, hoặc đồng dư với $0$ nếu $n$ chẵn theo môđun $2\pi$. *(HD: Dựa vào (9) hoặc bài tập 3).*
- **Bài 5.** Tứ giác $ABCD$ nội tiếp được khi và chỉ khi $(\overrightarrow{AB}, \overrightarrow{AD}) \equiv (\overrightarrow{CB}, -\overrightarrow{CD}) \pmod{2\pi}$.

*(Kì sau đăng tiếp)*
