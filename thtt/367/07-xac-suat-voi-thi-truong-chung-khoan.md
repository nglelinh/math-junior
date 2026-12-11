---
layout: thtt_article
title: "Xác suất với thị trường chứng khoán (Tiếp theo kì trước)"
slug: "07-xac-suat-voi-thi-truong-chung-khoan"
section: "Toán học & Đời sống"
author: "Đặng Hùng Thắng (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 367
month: "01"
year: 2008
magazine_pages: "14–15, 30"
pages: "14–15, 30"
lang: vi
permalink: /thtt/367/07-xac-suat-voi-thi-truong-chung-khoan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/photos/banner-doisong.webp' | relative_url }}" alt="Chuyên mục Toán học và Đời sống">
</figure>

Nhà đầu tư chứng khoán thành công là người quyết định đúng thời điểm mua vào và bán ra — trong lí thuyết xác suất gọi đó là **thời điểm dừng** (*stopping time*), và lựa chọn tối ưu gọi là **thời điểm dừng tối ưu** (*optimal stopping time*).

Giả sử nhà đầu tư đang nắm giữ một cổ phiếu có giá hiện tại là $a$, và đặt ra hai ngưỡng: giá trần $M$ và giá sàn $m$ ($m \le a \le M$). Quy tắc dừng của nhà đầu tư là: *"Sẽ bán cổ phiếu ngay khi giá chạm giá trần $M$ hoặc chạm giá sàn $m$"*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-07-bieudo.svg' | relative_url }}" alt="Biểu đồ dao động giá cổ phiếu giữa giá sàn m và giá trần M">
  <figcaption>Minh họa đường đi giá cổ phiếu xuất phát từ $a$ giữa giá sàn $m$ và giá trần $M$</figcaption>
</figure>

### Bài toán 3

*Với chiến lược dừng nêu trên (mỗi bước giá tăng $1$ đơn vị với xác suất $p$ hoặc giảm $1$ đơn vị với xác suất $q = 1 - p$), xét ba biến cố:*
- $A$: *Cổ phiếu đạt giá trần $M$ tại một thời điểm nào đó.*
- $B$: *Cổ phiếu đạt giá sàn $m$ tại một thời điểm nào đó.*
- $C$: *Giá cổ phiếu dao động mãi trong khoảng $(m; M)$ mà không bao giờ chạm $M$ hay $m$.*

*Hãy tính xác suất $P(A)$, $P(B)$ và $P(C)$.*

**Lời giải.** Kí hiệu $q = 1 - p$.

**a)** Gọi $u_k$ là xác suất để cổ phiếu chạm giá trần $M$ nếu giá hiện tại là $k$ ($m \le k \le M$). Ở bước tiếp theo, giá tăng lên $k+1$ (xác suất $p$) hoặc giảm xuống $k-1$ (xác suất $q$). Theo công thức xác suất toàn phần:

$$u_k = p u_{k+1} + q u_{k-1}.$$

Đây là dãy truy hồi tuyến tính cấp hai với phương trình đặc trưng:

$$px^2 - x + q = 0. \tag{1}$$

- **Trường hợp $p = 0{,}5$ ($q = 0{,}5$):** Phương trình (1) có nghiệm kép $\alpha = 1$, nên $u_k = C_1 k + C_2$. Với điều kiện biên $u_m = 0$, $u_M = 1$, ta giải được $C_1 = \dfrac{1}{M - m}$, $C_2 = -\dfrac{m}{M - m}$, suy ra $u_k = \dfrac{k - m}{M - m}$. Do đó:

$$P(A) = u_a = \frac{a - m}{M - m} \quad (p = 0{,}5). \tag{2a}$$

- **Trường hợp $p \ne 0{,}5$:** Phương trình (1) có hai nghiệm phân biệt $\alpha = \dfrac{q}{p}$ và $\beta = 1$, nên $u_k = C_1\alpha^k + C_2$. Từ $u_m = 0, u_M = 1$ tìm được $C_1 = -\dfrac{\alpha^{-m}}{1 - \alpha^{M-m}}$, $C_2 = \dfrac{1}{1 - \alpha^{M-m}}$, suy ra $u_k = \dfrac{1 - \alpha^{k-m}}{1 - \alpha^{M-m}}$. Do đó:

$$P(A) = u_a = \frac{1 - \left(\dfrac{q}{p}\right)^{a - m}}{1 - \left(\dfrac{q}{p}\right)^{M - m}} \quad (p \ne 0{,}5). \tag{3a}$$

**b)** Tương tự, gọi $v_k$ là xác suất chạm giá sàn $m$ khi xuất phát từ $k$, với điều kiện biên $v_m = 1$, $v_M = 0$:

- Nếu $p = 0{,}5$:

$$P(B) = v_a = \frac{M - a}{M - m}. \tag{2b}$$

- Nếu $p \ne 0{,}5$:

$$P(B) = v_a = \frac{\left(\dfrac{q}{p}\right)^{a - m} - \left(\dfrac{q}{p}\right)^{M - m}}{1 - \left(\dfrac{q}{p}\right)^{M - m}}. \tag{3b}$$

**c)** Từ (2a), (2b) và (3a), (3b), trong mọi trường hợp ta đều có $P(A) + P(B) = 1$, suy ra $P(C) = 0$ với mọi $p$. Như vậy chắc chắn sớm hay muộn cổ phiếu cũng chạm giá trần $M$ hoặc giá sàn $m$. $\square$

| $p$ | $q = 1 - p$ | $m$ | $a$ | $M$ | $P(A)$ | $P(B)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $0{,}5$ | $0{,}5$ | $10$ | $100$ | $110$ | $0{,}9$ | $0{,}1$ |
| $0{,}5$ | $0{,}5$ | $2000$ | $10000$ | $12000$ | $0{,}8$ | $0{,}2$ |
| $0{,}45$ | $0{,}55$ | $10$ | $100$ | $110$ | $0{,}134$ | $0{,}866$ |
| $0{,}4$ | $0{,}6$ | $10$ | $100$ | $110$ | $0{,}017$ | $0{,}983$ |
| $0{,}4$ | $0{,}6$ | $1$ | $100$ | $101$ | $0{,}667$ | $0{,}333$ |

### Bài toán 4

*Tính lợi nhuận trung bình mà nhà đầu tư thu được nếu theo quy tắc dừng trên.*

**Lời giải.** Gọi $X$ là biến ngẫu nhiên rời rạc chỉ lợi nhuận của nhà đầu tư: $X = M - a$ với xác suất $P(A)$ và $X = m - a$ với xác suất $P(B)$. Lợi nhuận trung bình là kì vọng:

$$E(X) = (M - a)P(A) + (m - a)P(B) = M P(A) + m P(B) - a.$$

- **Nếu $p = 0{,}5$:** Thay (2a), (2b) vào ta có:

$$E(X) = \frac{M(a - m) + m(M - a) - a(M - m)}{M - m} = 0.$$

Nghĩa là nếu xác suất lên và xuống giá bằng nhau thì trung bình nhà đầu tư sẽ "hòa vốn" bất kể chọn $M$ và $m$ như thế nào.

- **Nếu $p \ne 0{,}5$:** Thay (3a), (3b) vào ta có:

$$E(X) = \frac{\left(\dfrac{q}{p}\right)^M(a - m) + \left(\dfrac{q}{p}\right)^m(M - a) - \left(\dfrac{q}{p}\right)^a(M - m)}{\left(\dfrac{q}{p}\right)^m - \left(\dfrac{q}{p}\right)^M}. \quad \square$$

### Bài toán 5 *(Dành cho bạn đọc)*

*Giả sử cổ phiếu đang có giá $a$ và xác suất tăng $1$ đơn vị là $p$ đã biết. Nhà đầu tư phải chọn giá trần $M$ và giá sàn $m$ như thế nào để:*
*a) Trung bình nhà đầu tư có lãi?*
*b) Trung bình nhà đầu tư đạt lợi nhuận lớn nhất (chiến lược dừng tối ưu)?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/photos/chungkhoan-chart.webp' | relative_url }}" alt="Minh họa biểu đồ tăng trưởng chứng khoán">
</figure>
