---
layout: thtt_article
title: "Sao không có điểm? & Giải đáp bài «Một tiếp tuyến đi đâu?»"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Nguyễn Thị Thu Hương, Ngọc Hiển"
issue: 369
month: "03"
year: 2008
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/369/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/photos/banner-sailam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## SAO KHÔNG CÓ ĐIỂM?

Trong giờ trả bài kiểm tra môn toán, Nam băn khoăn: sao bài giải bất phương trình của mình cô giáo không cho điểm mà lại phê bên lề: *Xem lại kiến thức cơ bản, tự tìm chỗ sai, làm lại bài và nộp cho cô.* Sau một hồi suy nghĩ mà Nam nghĩ vẫn chưa ra chỗ sai mà nghiệm tìm được thử vào bất phương trình vẫn thấy đúng. Bạn hãy giúp Nam tìm ra chỗ sai nhé. Sau đây là đề bài và lời giải của Nam:

- **Giải bất phương trình:**

$$2^{\sqrt[12]{\sin x}} + 3^{\log_{\sqrt{3}}\sqrt[3]{2^{\sqrt[4]{\sin x}}}} \le 2^{\sqrt[6]{\sin x} + 1}. \qquad (1)$$

- **Điều kiện:** $0 \le \sin x \le 1. \qquad (2)$

Ta có

$$(1) \Leftrightarrow 2^{\sqrt[12]{\sin x}} + 3^{\log_3 2^{\sqrt[4]{\sin x}}} \le 2 \cdot 2^{\sqrt[6]{\sin x}} \Leftrightarrow 2^{\sqrt[12]{\sin x}} + 2^{\sqrt[4]{\sin x}} \le 2 \cdot 2^{\sqrt[6]{\sin x}}.$$

Đặt $t = 2^{\sqrt[12]{\sin x}}$ ($t \in [1; 2]$). Khi đó

$$t + t^3 \le 2t^2 \Leftrightarrow t(t - 1)^2 \le 0 \Rightarrow t = 1 \quad (\text{vì } t \ge 1).$$

Do đó $2^{\sqrt[12]{\sin x}} = 1 \Leftrightarrow \sin x = 0 \Leftrightarrow x = k\pi \ (k \in \mathbb{Z})$ (thỏa mãn $(2)$).

Vậy bất phương trình có nghiệm $x = k\pi \ (k \in \mathbb{Z})$.

*(Nguyễn Thị Thu Hương, GV THPT chuyên Hưng Yên)*

## Giải đáp bài: MỘT TIẾP TUYẾN ĐI ĐÂU?

*(Đề đăng trên THTT số 366, tháng 12 năm 2007)*

Nguyên nhân một tiếp tuyến chung bị "mất tích" trong lời giải đã nêu chính là việc bạn Tí đã xét thiếu trường hợp tiếp tuyến chung có phương song song với trục $Oy$.

Ta biết rằng hai đường tròn cắt nhau thì số tiếp tuyến chung của chúng phải là $2$. Như vậy nếu từ điều kiện tiếp xúc của $(C_1)$ và $(C_2)$ với đường thẳng $(\Delta)$ có phương trình $ax - y + b = 0$ chỉ tìm được một tiếp tuyến chung thì ta phải tìm tiếp tuyến chung thứ hai dưới dạng $(\Delta_2): x + c = 0$. Với bài toán này tiếp tuyến chung thứ hai cần tìm có phương trình $x + 1 = 0$. (Kết quả này có được nhờ điều kiện tiếp xúc của các đường tròn $(C_1)$ và $(C_2)$ với đường thẳng $(\Delta_2)$.)

**Kết luận.** Phương trình hai tiếp tuyến chung thỏa mãn đề bài là

$$\Delta_1: y = \frac{4}{3}x - \frac{11}{3}; \qquad \Delta_2: x + 1 = 0.$$

*Nhận xét (Ngọc Hiển).* Các bạn có lời phân tích sai lầm tốt hơn cả: Phạm Văn Cảnh (THPT chuyên Lê Hồng Phong, Nam Định), Hoàng Tuấn Anh, Lê Thanh Hà (Thanh Hóa), Phan Minh Thắng (THPT chuyên Phan Bội Châu, Nghệ An), Lê Quang Vinh (THPT chuyên Lê Quý Đôn, Bình Định).
