---
layout: thtt_article
title: "Về cách lập ma phương"
slug: "08-ve-cach-lap-ma-phuong"
section: "Từ kho tàng toán học"
author: "Trần Việt Hùng (Sở GD&ĐT Sóc Trăng)"
issue: 376
month: "10"
year: 2008
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/376/08-ve-cach-lap-ma-phuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/photos/muc-kho-tang-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Từ kho tàng toán học">
</figure>

*Ma phương* (viết tắt là MP) bậc $n$ là một bảng hình vuông kích thước $n \times n$ ô, mỗi ô ghi một số sao cho tổng các số ở mỗi hàng bằng tổng các số ở mỗi cột và bằng tổng các số ở mỗi đường chéo (gọi là *hằng số của ma phương*). Ma phương $M_n(a, d)$ bậc $n$ gồm $n^2$ số hạng liên tiếp của một cấp số cộng $a + d, a + 2d, \dots, a + n^2 d$ có hằng số $S_n(a, d) = \dfrac{na + n(n^2 + 1)d}{2}$. Nói riêng $M_n = M_n(0, 1)$ gồm các số từ $1$ đến $n^2$ có hằng số $S_n = \dfrac{n(n^2 + 1)}{2}$.

Tiếp nối bài viết *Ma phương bậc chẵn* của tác giả Nguyễn Xuân Huy (THTT số 304, tháng 10/2002), bài này cung cấp một cách lập MP bậc chẵn ở dạng tổng quát hơn.

## Một cách lập ma phương bậc chẵn ($n = 2k$)

**Bước 1. Xác định các yếu tố của bảng hình vuông $n \times n$ ô.**
Vẽ bảng hình vuông $ABCD$ kích thước $n \times n$ ô vuông. Gọi $E, H, F, K$ theo thứ tự là trung điểm của $AB, BC, CD, DA$; $O$ là tâm và $AC$ là đường chéo chính (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Chia bảng vuông ABCD thành 4 bảng con k x k">
  <figcaption>Hình 1</figcaption>
</figure>

**Bước 2. Tạo mẫu cho bảng hình vuông $k \times k$ ô ($AEOK$).**
Đặt $p = \left[\dfrac{k}{2}\right]$ ($p = \dfrac{k}{2}$ nếu $k$ chẵn, $p = \dfrac{k - 1}{2}$ nếu $k$ lẻ). Điền các chữ **T, Đ, N** vào các ô của $AEOK$ (mỗi ô không quá một chữ):
- *QT 2.1:* Điền chữ **T** sao cho mỗi hàng và mỗi cột có đúng $p$ chữ **T**.
- *QT 2.2 (với $k$ lẻ):* Điền chữ **Đ** vào các ô còn trống không nằm trên đường chéo chính sao cho mỗi hàng và mỗi cột có đúng một chữ **Đ**.
- *QT 2.3 (với $k$ lẻ):* Điền chữ **N** vào các ô còn trống không nằm trên đường chéo chính sao cho mỗi hàng và mỗi cột có đúng một chữ **N**.

**Bước 3. Hoàn chỉnh mẫu cho bảng hình vuông $n \times n$ ô.**
Điền tiếp vào ba bảng $OEBH, OHCF, OFDK$:
- *QT 3.1:* Điền chữ **T** vào ô đối xứng với ô có chữ **T** của $AEOK$ qua tâm $O$, qua trục đứng $EF$ và qua trục ngang $KH$.
- *QT 3.2 (với $k$ lẻ):* Điền chữ **Đ** vào ô đối xứng với ô có chữ **Đ** của $AEOK$ qua trục đứng $EF$.
- *QT 3.3 (với $k$ lẻ):* Điền chữ **N** vào ô đối xứng với ô có chữ **N** của $AEOK$ qua trục ngang $KH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Mẫu chữ T, Đ, N cho bảng 10 x 10 ô">
  <figcaption>Hình 2 — Mẫu cho bảng 10 × 10 ô</figcaption>
</figure>

**Bước 4. Lập bảng gồm $n^2$ số theo thứ tự cấp số cộng.**
Điền $n^2$ số $a + d, a + 2d, \dots, a + n^2d$ theo thứ tự từ trái sang phải, từ trên xuống dưới.

**Bước 5. Thực hiện việc chuyển số theo mẫu đã tạo:**
- *QT 5.1:* Giữ nguyên các số trong những ô không có chữ **T, Đ, N**.
- *QT 5.2:* Tráo đổi hai số ở hai ô có chữ **T** đối xứng nhau qua tâm $O$.
- *QT 5.3 (với $k$ lẻ):* Tráo đổi hai số ở hai ô có chữ **Đ** đối xứng nhau qua trục đứng $EF$.
- *QT 5.4 (với $k$ lẻ):* Tráo đổi hai số ở hai ô có chữ **N** đối xứng nhau qua trục ngang $KH$.

Trên Hình 3 là một ma phương bậc $10$ gồm các số từ $1$ đến $100$ với hằng số $S_{10} = 505$, được lập từ mẫu ở Hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/08-hinh-3.svg' | relative_url }}" alt="Hình 3 — Ma phương bậc 10 có hằng số 505">
  <figcaption>Hình 3 — Ma phương bậc 10 (S₁₀ = 505)</figcaption>
</figure>

*Chú ý:* (1) Nếu bậc chẵn chia hết cho $4$ thì chỉ cần thực hiện các quy tắc QT 2.1, QT 3.1, QT 5.1, QT 5.2. (2) Lấy đối xứng một MP qua tâm $O$ hay trục đứng/ngang ta được một MP mới. (3) Mỗi cách tạo mẫu ở Bước 2 cho một MP tương ứng. *(Kì sau đăng tiếp)*
