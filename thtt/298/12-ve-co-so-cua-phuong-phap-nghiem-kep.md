---
layout: thtt_article
title: "Về cơ sở của phương pháp nghiệm kép"
slug: "12-ve-co-so-cua-phuong-phap-nghiem-kep"
section: "Diễn đàn dạy học toán"
author: "Đặng Hùng Thắng (ĐHKHTN – ĐHQG Hà Nội)"
issue: 298
month: "04"
year: 2002
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/298/12-ve-co-so-cua-phuong-phap-nghiem-kep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Theo quy định của Bộ GD và ĐT kể từ năm học 2000–2001 không được dùng phương pháp nghiệm kép để giải quyết các bài toán về tiếp tuyến và sự tiếp xúc của hai đồ thị vì nó "thiếu cơ sở lí thuyết". Thực tế cho thấy nhiều giáo viên và học sinh rất lúng túng khi không được dùng phương pháp nghiệm kép, trong khi phương pháp này thực sự có hiệu quả.

Trước hết hãy nhắc lại khái niệm sự tiếp xúc của đồ thị hai hàm số và khái niệm nghiệm bội của đa thức.

**Định nghĩa.**
1. Đồ thị hai hàm số $y = f(x)$ và $y = g(x)$ được gọi là tiếp xúc với nhau tại điểm có hoành độ $x = x_0$ nếu
$$\begin{cases} f(x_0) = g(x_0) \\ f'(x_0) = g'(x_0). \end{cases} \qquad (1)$$
2. Giả sử $F(x)$ là một đa thức. Số $x_0$ được gọi là nghiệm bội của $F(x)$ nếu $F(x)$ chia hết cho $(x - x_0)^2$, tức là $F(x)$ có dạng $F(x) = (x - x_0)^2 Q(x)$ ở đó $Q(x)$ là một đa thức. Trong trường hợp $F(x)$ là một tam thức bậc $2$, nghiệm bội được gọi là nghiệm kép.

Chú ý rằng chúng ta *chỉ có khái niệm nghiệm bội đối với đa thức*.

Định lí sau đây sẽ chứng tỏ rằng phương pháp nghiệm kép là có cơ sở toán học khi chúng ta xét sự tiếp xúc của hai đồ thị các hàm phân thức hữu tỉ.

**Định lí.** *Cho hai phân thức hữu tỉ*
$$f(x) = \frac{P(x)}{Q(x)}, \qquad g(x) = \frac{U(x)}{V(x)}.$$
*Khi đó đồ thị hai hàm số $y = f(x)$ và $y = g(x)$ tiếp xúc với nhau tại điểm có hoành độ $x = x_0$ khi và chỉ khi phương trình*
$$P(x)V(x) - Q(x)U(x) = 0$$
*có nghiệm bội $x = x_0$ với $Q(x_0) \ne 0, V(x_0) \ne 0$ (tức là $x_0$ thuộc miền xác định của $f(x)$ và $g(x)$).*

Vì đa thức cũng là một phân thức hữu tỉ (khi đa thức ở mẫu thức là đa thức hằng số) nên ta có các hệ quả sau thường dùng trong chương trình phổ thông trung học.

**Hệ quả.**
- **HQ1.** Đường thẳng $y = kx + h$ là tiếp tuyến với đồ thị hàm đa thức $y = P(x)$ khi và chỉ khi phương trình $P(x) - (kx + h) = 0$ có nghiệm bội.
- **HQ2.** Đường thẳng $y = kx + h$ là tiếp tuyến với đồ thị của phân thức hữu tỉ $y = \dfrac{P(x)}{Q(x)}$ khi và chỉ khi phương trình $P(x) - Q(x)(kx + h) = 0$ có nghiệm bội $x = x_0$ với $Q(x_0) \ne 0$.

Nói riêng:
- **HQ3.** Đường thẳng $y = kx + h$ là tiếp tuyến với đồ thị hàm số $y = \dfrac{ax^2 + bx + c}{mx + n}$ khi và chỉ khi phương trình bậc hai $ax^2 + bx + c - (mx + n)(kx + h) = 0$ có nghiệm kép ($\Delta = 0$).
- **HQ4.** Đường thẳng $y = kx + h$ là tiếp tuyến với đồ thị hàm số $y = \dfrac{ax + b}{mx + n}$ khi và chỉ khi phương trình bậc hai $ax + b - (mx + n)(kx + h) = 0$ có nghiệm kép ($\Delta = 0$).

Để chứng minh định lí ta cần đến bổ đề sau khá quen thuộc và dễ dàng chứng minh.

**Bổ đề.** *Đa thức $F(x)$ có nghiệm bội $x = x_0$ khi và chỉ khi $F(x_0) = F'(x_0) = 0$.*

Quả vậy nếu $x_0$ là nghiệm bội của phương trình $F(x) = 0$ thì do định nghĩa $F(x) = (x - x_0)^2 Q(x)$. Suy ra $F'(x) = (x - x_0)^2 Q'(x) + 2(x - x_0)Q(x) \implies F(x_0) = F'(x_0) = 0$. Đảo lại giả sử $F(x_0) = F'(x_0) = 0$. Vì $F(x_0) = 0 \implies F(x) = (x - x_0)G(x) \implies F'(x) = (x - x_0)G'(x) + G(x) \implies G(x_0) = F'(x_0) = 0 \implies G(x) = (x - x_0)Q(x)$. Vậy $F(x) = (x - x_0)^2 Q(x)$ tức là $F(x)$ có nghiệm bội $x = x_0$.

**Chứng minh định lí.** Giả sử đồ thị các hàm số $f(x)$ và $g(x)$ tiếp xúc nhau tại điểm có hoành độ $x = x_0$. Khi đó từ $(1)$ có:
$$\frac{P(x_0)}{Q(x_0)} = \frac{U(x_0)}{V(x_0)} \qquad (2)$$
$$\frac{P'(x_0)Q(x_0) - P(x_0)Q'(x_0)}{Q^2(x_0)} = \frac{U'(x_0)V(x_0) - U(x_0)V'(x_0)}{V^2(x_0)}. \qquad (3)$$
Đặt $q = Q(x_0) \ne 0$, $v = V(x_0) \ne 0$, $p = P(x_0)$, $u = U(x_0)$, $p' = P'(x_0)$, $q' = Q'(x_0)$, $u' = U'(x_0)$, $v' = V'(x_0)$.

Từ $qv \ne 0$ và $(2)$ suy ra $P(x_0)V(x_0) = Q(x_0)U(x_0)$ hay $qu = pv$ $(4)$.
Từ $(3)$ có $(p'q - pq')v^2 = (u'v - uv')q^2$ $(5)$.
- Nếu $pu \ne 0$, nhân theo từng vế của $(4)$ và $(5)$ được:
$$(p'q - pq')v^2 qu = (u'v - uv')q^2 pv \iff (p'v + pv')q^2 vu = (q'u + qu')v^2 pq.$$
Theo $(4)$ thì $qu \cdot qv = pv \cdot qv \ne 0$ nên suy ra $p'v + pv' = q'u + qu'$ hay
$$P'(x_0)V(x_0) + P(x_0)V'(x_0) = Q'(x_0)U(x_0) + Q(x_0)U'(x_0). \qquad (6)$$
- Nếu $pu = 0$ thì từ $(2)$ có $p = u = 0$, thay vào $(5)$ được $p'qv^2 = u'vq^2 \implies p'v = u'q$. Từ điều này cùng với $p = u = 0$ cũng suy ra $(6)$.

Tóm lại, từ $(4), (6)$ và bổ đề ta kết luận rằng phương trình $P(x)V(x) - Q(x)U(x) = 0$ có nghiệm bội $x = x_0$.

Đảo lại nếu $x = x_0$ với $Q(x_0)V(x_0) \ne 0$ là nghiệm bội của phương trình $P(x)V(x) - Q(x)U(x) = 0$ thì từ $(4)$ và $(6)$ biến đổi ngược lại ta sẽ suy ra $(2)$ và $(3)$. Theo $(1)$ đồ thị hai hàm số tiếp xúc với nhau tại điểm có hoành độ $x = x_0$.

Chúng tôi cho rằng trong sách giáo khoa nên trình bày định lí nói trên (có thể không chứng minh hoặc chứng minh với chữ nhỏ) để làm cơ sở lí thuyết cho phương pháp nghiệm bội. Từ đó cho phép học sinh được sử dụng phương pháp này khi giải các bài toán về sự tiếp xúc của đồ thị hai hàm phân thức hữu tỉ cũng như bài toán về tiếp tuyến với đồ thị hàm phân thức hữu tỉ.
