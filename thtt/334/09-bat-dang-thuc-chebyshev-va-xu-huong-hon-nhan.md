---
layout: thtt_article
title: "Bất đẳng thức Trê-bư-sép và xu hướng hôn nhân"
slug: "09-bat-dang-thuc-chebyshev-va-xu-huong-hon-nhan"
section: "Toán học và Đời sống"
author: "Lê Quang Nẫm"
issue: 334
month: "04"
year: 2005
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/334/09-bat-dang-thuc-chebyshev-va-xu-huong-hon-nhan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/photos/banner-toan-hoc-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học và Đời sống">
</figure>

*Lê Quang Nẫm (Khoa Toán – Tin học, ĐHKHTN, ĐHQG TP Hồ Chí Minh)*

Với những kiến thức toán học quen thuộc và một chút tưởng tượng, chúng ta có thể rút ra những mô hình thú vị về cuộc sống xung quanh. Ta thử dùng *bất đẳng thức Trê-bư-sép* (Chebyshev) để xem xét xu hướng hôn nhân trong xã hội.

### Bất đẳng thức Trê-bư-sép

Cho hai dãy số thực có thứ tự $a_1 \le a_2 \le \dots \le a_n$ và $b_1 \le b_2 \le \dots \le b_n$ $(*)$. Khi đó ta có:

$$\frac{a_1 b_n + a_2 b_{n-1} + \dots + a_n b_1}{n} \le \left(\frac{a_1 + a_2 + \dots + a_n}{n}\right)\left(\frac{b_1 + b_2 + \dots + b_n}{n}\right) \le \frac{a_1 b_1 + a_2 b_2 + \dots + a_n b_n}{n}.$$

### Mô hình ghép cặp hôn nhân

Giả sử trong một nước $A$ có $n$ cô gái $G_1, G_2, \dots, G_n$ với chiều cao $a_1 \le a_2 \le \dots \le a_n$ và $n$ chàng trai $B_1, B_2, \dots, B_n$ với chiều cao $b_1 \le b_2 \le \dots \le b_n$. Ngoài cách ghép cặp ngẫu nhiên, ta xét hai xu hướng ghép cặp cực đoan nhất:
- **Xu hướng tương ứng (Corresponding Trend, CR):** Thấp lấy thấp, cao lấy cao ($G_i$ lấy $B_i$).
- **Xu hướng bổ sung (Complementary Trend, CP):** Thấp nhiều lấy cao nhiều, thấp ít lấy cao ít ($G_i$ lấy $B_{n+1-i}$).

Giả định rằng mọi cặp vợ chồng đều có con, và nếu mẹ cao $a$, cha cao $b$ thì chiều cao trung bình của các con là $\alpha\,ab$ ($\alpha$ là hằng số tỉ lệ). Khi đó:
- **Hôn nhân ngẫu nhiên:** chiều cao trung bình thế hệ sau xấp xỉ
$$H_e = \alpha\left(\frac{a_1 + \dots + a_n}{n}\right)\left(\frac{b_1 + \dots + b_n}{n}\right).$$
- **Xu hướng tương ứng (CR):** chiều cao trung bình thế hệ sau là
$$H_R = \alpha\left(\frac{a_1 b_1 + a_2 b_2 + \dots + a_n b_n}{n}\right).$$
- **Xu hướng bổ sung (CP):** chiều cao trung bình thế hệ sau là
$$H_P = \alpha\left(\frac{a_1 b_n + a_2 b_{n-1} + \dots + a_n b_1}{n}\right).$$

Theo bất đẳng thức Trê-bư-sép, ta luôn có:

$$H_P \le H_e \le H_R.$$

### Các kết luận vui từ mô hình

- **Kết luận 1:** Hôn nhân theo xu hướng tương ứng (CR) cho ra đời thế hệ sau có chiều cao trung bình lớn hơn hôn nhân ngẫu nhiên; ngược lại, xu hướng bổ sung (CP) cho chiều cao trung bình thấp hơn hôn nhân ngẫu nhiên.
- **Kết luận 2:** Dựa trên Luật số lớn trong xác suất thống kê, nếu chiều cao trung bình của một xã hội ngày càng tăng thì xu hướng hôn nhân thiên về tương ứng (CR), còn nếu giảm thì thiên về bổ sung (CP).
- **Kết luận 3:** Nếu bỏ qua các yếu tố khác như chế độ dinh dưỡng và môi trường sống, số liệu 70 năm (1930–2000) cho thấy chiều cao trung bình người Nhật tăng $15\text{ cm}$ trong khi ở nước ta tăng ít hơn, gợi ra nhận xét vui rằng hôn nhân ở Nhật thiên về xu hướng tương ứng còn ở ta thiên về xu hướng bổ sung.
- **Kết luận 4:** Vì tỉ lệ nam nữ và chiều cao trung bình hai phái ở mỗi nước gần tương đương nhau, theo xu hướng (CR) mỗi người thường kết hôn với người có chiều cao gần bằng mình — vừa hài hòa về mặt xã hội vừa làm chiều cao trung bình tăng dần.

*(Dĩ nhiên, đây là mô hình toán học giải trí đã đơn giản hóa và bỏ qua nhiều yếu tố sinh học, dinh dưỡng và nhân khẩu học trong thực tế.)*
