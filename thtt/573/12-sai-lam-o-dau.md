---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 569 – Giá trị x nào?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Văn Xá"
issue: 573
month: 3
year: 2025
magazine_pages: "47, 15"
pages: "47, 15"
lang: vi
permalink: /thtt/573/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/photos/sec-sailamodau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Bài toán tổ hợp

*(Đề đăng trên TH&TT số 569, tháng 11 năm 2024)*

**Phân tích sai lầm.** Cả hai lời giải đều chưa đúng. Bởi lẽ:
- *Ở lời giải 1,* xếp $6$ người từng cặp vào $3$ phòng, người ta không xếp vị trí chỗ ngồi ở các phòng nên không gian mẫu chưa chính xác. Hơn nữa ở các bước xếp người vào các phòng đã bị nhầm. Chẳng hạn nếu ở bước 1, 2, 3 và 4 đã chọn được $4$ người ở $2$ lớp A và B thì bước cuối sẽ không xếp được. Ví dụ phòng 1 có $1$ học sinh lớp A và $1$ học sinh lớp B; và phòng 2 cũng có $1$ học sinh lớp A và $1$ học sinh lớp B thì khi đó bắt buộc phòng số 3 sẽ có $2$ học sinh lớp C.
- *Ở lời giải 2,* để bước 3 không có $2$ học sinh của cùng $1$ lớp được xếp vào thì ở bước 2, chọn $2$ người không trùng với $2$ lớp của phòng 1. Chẳng hạn nếu phòng 1 có $2$ học sinh lớp A và B thì phòng 2 phải chọn $2$ học sinh lớp A và C hoặc B và C. Nên số cách xếp ở bước 2 phải là $C_4^2 - 1 - 1 = 4$.

**Lời giải đúng.** Sau đây là $2$ cách giải đúng.

- **Cách 1.** Xếp $6$ người vào $3$ phòng, mỗi phòng có $2$ người nên trong $6$ người ta lần lượt chọn tùy ý $2$ người vào một phòng, vì vậy không gian mẫu có $n(\Omega) = C_6^2 \cdot C_4^2 \cdot C_2^2 = 90$.
  Gọi $A$ là biến cố không có hai học sinh cùng lớp nào được phân công vào cùng một phòng.
  - *Bước 1:* chọn $2$ người vào phòng 1, trong $6$ người sẽ có $C_6^2$ nhóm $2$ người, trong đó có $3$ cặp cùng lớp. Vì vậy vào phòng 1 có $C_6^2 - 3 = 12$ cách chọn.
  - *Bước 2:* chọn $2$ người vào phòng 2, trong $4$ người còn lại sẽ có $C_4^2$ nhóm $2$ người, trong đó có $1$ cặp cùng lớp và sẽ không chọn cặp học sinh trùng cặp lớp ở phòng 1. Vì vậy vào phòng 2 có $C_4^2 - 1 - 1 = 4$ cách chọn.
  - *Bước 3:* xếp $2$ người còn lại vào phòng cuối cùng, có $1$ cách.
  Do đó $n(A) = 12 \cdot 4 = 48$, cho nên $P(A) = \dfrac{48}{90} = \dfrac{8}{15}$. Chọn B.

- **Cách 2.** $\overline{A}$ là biến cố có ít nhất hai học sinh cùng lớp được phân công vào cùng một phòng.
  - *TH1:* Cả $2$ học sinh của cả $3$ lớp ngồi cùng phòng thì có $C_3^1 \cdot C_2^1 = 6$ (cách).
  - *TH2:* Chỉ có đúng $1$ lớp có $2$ học sinh ngồi cùng phòng. Chọn $1$ cặp học sinh để xếp vào một phòng có $C_3^1$ cách, chọn phòng có $3$ cách. Xen kẽ $4$ học sinh của $2$ lớp còn lại và xếp vào $2$ phòng còn lại có $C_2^1 \cdot 2! = 4$ cách. Suy ra có $3 \cdot 3 \cdot 4 = 36$ cách.
  Vậy $n(\overline{A}) = 6 + 36 = 42$, $P(\overline{A}) = \dfrac{42}{90} = \dfrac{7}{15}$, suy ra $P(A) = 1 - P(\overline{A}) = \dfrac{8}{15}$. Chọn B.

*Nhận xét (Kihivi):* Hoan nghênh bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng.

---

### Đề kỳ này: Giá trị $x$ nào?

**Đề bài.** *Tìm $x$ để $x^2 + x - 2,\ x^2 + x - 2,\ 2x^2 + 4x$ là ba số hạng liên tiếp của một cấp số nhân.*

- **Lời giải của bạn Thái:** Ba số $x^2 + x - 2,\ x^2 + x - 2,\ 2x^2 + 4x$ là ba số hạng liên tiếp của một cấp số nhân khi và chỉ khi:
  $$(x^2 + x - 2)^2 = (x^2 + x - 2)(2x^2 + 4x) \Leftrightarrow (x^2 + x - 2)(x^2 + 3x + 2) = 0 \Leftrightarrow x = -2,\ x = -1,\ x = 1.$$
  Vậy $x = -2,\ x = -1,\ x = 1$ là các giá trị cần tìm.

- **Lời giải của bạn Cường:** Ba số $x^2 + x - 2,\ x^2 + x - 2,\ 2x^2 + 4x$ là ba số hạng liên tiếp của một cấp số nhân, mà $x^2 + x - 2 = x^2 + x - 2$ nên cấp số nhân đó có công bội $q = 1$. Vì thế ta có:
  $$x^2 + x - 2 = x^2 + x - 2 = 2x^2 + 4x \Leftrightarrow x^2 + 3x + 2 = 0 \Leftrightarrow x = -2,\ x = -1.$$
  Vậy $x = -2,\ x = -1$ là các giá trị cần tìm.

**Theo các bạn, lời giải của bạn nào là đúng?**
*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
