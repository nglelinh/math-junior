---
layout: thtt_article
title: "Thêm một ứng dụng của hàm số ngược"
slug: "14-them-mot-ung-dung-cua-ham-so-nguoc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Hồ Công Dũng (Trường chuyên Trần Hưng Đạo - Bình Thuận)"
issue: 249
month: "03"
year: 1998
magazine_pages: "23–24"
pages: "23–24"
lang: vi
permalink: /thtt/249/14-them-mot-ung-dung-cua-ham-so-nguoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/photos/tim-hieu-sau-them.webp' | relative_url }}" alt="Tìm hiểu sâu thêm toán học phổ thông — THTT Số 249">
</figure>

Ngoài những tính chất và ứng dụng của hàm số ngược đã được trình bày trong các tài liệu giáo khoa, trong khuôn khổ bài báo này tôi xin được giới thiệu với bạn đọc một số tính chất khác của hàm số ngược và một ứng dụng của nó.

## Các tính chất khác

**Mệnh đề 1.** *Cho hàm số $y = f(x)$ có hàm số ngược $y = f^{-1}(x)$. Ta có: $f$ là hàm đồng biến $\Leftrightarrow f^{-1}$ là hàm đồng biến.*

**Chứng minh.** Giả sử $x_1, x_2 \in D_f:\; x_1 > x_2$. Đặt $y_1 = f(x_1),\; y_2 = f(x_2)$. Theo định nghĩa hàm số ngược ta có:
$$x_1 = f^{-1}(y_1);\qquad x_2 = f^{-1}(y_2).$$
Nên ta có $f$ đồng biến $\Leftrightarrow f(x_1) > f(x_2) \Leftrightarrow y_1 > y_2 \Leftrightarrow f^{-1}(y_1) > f^{-1}(y_2) \Leftrightarrow f^{-1}$ là hàm đồng biến.

**Mệnh đề 2.** *Cho $y = f(x)$ là hàm đồng biến, có hàm ngược $y = f^{-1}(x)$. Đồ thị $(c): y = f(x)$ và $(c'): y = f^{-1}(x)$ có điểm chung $M_0(x_0, y_0)$ thì $M_0$ nằm trên đường phân giác $(T): y = x$.*

**Chứng minh.** Giả sử $M_0(x_0, y_0) \in (c) \cap (c') \Rightarrow \begin{cases} M_0(x_0, y_0) \in (c) \\ M_0(x_0, y_0) \in (c'). \end{cases}$
Vì $(c)$ và $(c')$ đối xứng nhau qua đường phân giác $(T): y = x$ nên ta có $(x_0, y_0), (y_0, x_0) \in (c) \Rightarrow \begin{cases} y_0 = f(x_0) \\ x_0 = f(y_0). \end{cases}$
Do $f$ đồng biến nên:
$$x_0 \ge y_0 \Leftrightarrow f(x_0) \ge f(y_0) \Leftrightarrow y_0 \ge x_0.$$
Vì các bất đẳng thức trên là đúng nên ta phải có $x_0 = y_0 \Rightarrow M_0 \in (T)$.

Như vậy từ 2 mệnh đề được chứng minh trên, xét dưới góc độ phương trình ta suy trực tiếp mệnh đề sau:

**Mệnh đề 3.** *Cho $y = f(x)$ là hàm đồng biến, có hàm ngược $y = f^{-1}(x)$. Ta có phép biến đổi phương trình sau:*
$$f(x) = f^{-1}(x) \Leftrightarrow \begin{cases} f(x) = x \\ x \in D_f \cap D_{f^{-1}} \end{cases} \qquad (1)$$
*hoặc:*
$$f(x) = f^{-1}(x) \Leftrightarrow \begin{cases} f^{-1}(x) = x \\ x \in D_f \cap D_{f^{-1}}. \end{cases} \qquad (2)$$

Như vậy việc giải phương trình $f(x) = f^{-1}(x)$ ta thay thế được bởi các hệ tương đương (1) hoặc (2). Việc lựa chọn hệ (1) hoặc hệ (2) sao cho lời giải bài toán đơn giản gọn nhẹ thì tùy thuộc vào từng phương trình cụ thể.

## Một số bài tập minh họa

Vì các bài tập được xét ở phần này, các hàm số được đưa vào phương trình dễ chứng minh tính đồng biến nên tôi xin được chỉ ra, phần chứng minh bạn đọc tự kiểm tra.

**Bài toán 1.** Giải phương trình:
$$x^3 - 6 = \sqrt[3]{x + 6}.$$

*Giải.* Phương trình xác định $\forall x \in \mathbb{R}$.
Xét hàm số $y = x^3 - 6$, xác định $\forall x \in \mathbb{R}$ và có miền giá trị $T = \mathbb{R}$.
Ta có $y = x^3 - 6 \Rightarrow x = \sqrt[3]{y + 6} \Rightarrow y = \sqrt[3]{x + 6}$ là hàm số ngược của $y = x^3 - 6$ trên tập $\mathbb{R}$.
Mặt khác $y = x^3 - 6$ là hàm số đồng biến nên ta có:
$$x^3 - 6 = \sqrt[3]{x + 6} \Leftrightarrow \begin{cases} x^3 - 6 = x \\ x \in \mathbb{R} \end{cases} \Leftrightarrow \begin{cases} x^3 - x - 6 = 0 \\ x \in \mathbb{R} \end{cases} \Leftrightarrow \begin{cases} (x - 2)(x^2 + 2x + 3) = 0 \\ x \in \mathbb{R} \end{cases} \Leftrightarrow x = 2.$$
Vậy phương trình có nghiệm duy nhất $x = 2$.

**Bài toán 2.** Giải phương trình $\sin x = \arcsin x$.

*Giải.* Tập xác định của phương trình: $D = [-1; 1]$.
Ta có $y = \sin x$ và $y = \arcsin x$ là hai hàm số ngược nhau trên đoạn $[-1, 1]$. Mặt khác $y = \sin x$ đồng biến trên đoạn $[-1, 1]$ nên ta có:
$$\sin x = \arcsin x \Leftrightarrow \begin{cases} \sin x = x \\ x \in [-1, 1]. \end{cases}$$
Xét hàm số $y = \sin x - x$ trên đoạn $[-1, 1] \Rightarrow y' = \cos x - 1 \le 0,\; \forall x \in [-1, 1] \Rightarrow y$ nghịch biến trên đoạn $[-1, 1]$.
Mặt khác vì $y(0) = 0 \Rightarrow$ phương trình $\sin x - x = 0$ có nghiệm duy nhất $x = 0 \in [-1, 1]$, hay $\sin x = \arcsin x$ có nghiệm duy nhất $x = 0$.

**Bài toán 3.** Giải phương trình:
$$a^5 + x = \sqrt[5]{a - x}.$$

*Giải.* Tập xác định của phương trình: $D = \mathbb{R}$.
Ta xét phương trình như phương trình của biến số $a$. Khi đó ta xét $y = f(a) = a^5 + x$.
Ta có $y = a^5 + x \Leftrightarrow a^5 = y - x \Leftrightarrow a = \sqrt[5]{y - x} \Rightarrow$ hàm số $y = \sqrt[5]{a - x}$ là hàm ngược của $y = a^5 + x,\; \forall a \in \mathbb{R}$.
Mặt khác $y = a^5 + x$ là hàm đồng biến trên $\mathbb{R}$ nên ta có:
$$a^5 + x = \sqrt[5]{a - x} \Leftrightarrow \begin{cases} a^5 + x = a \\ a \in \mathbb{R} \end{cases} \Leftrightarrow x = a - a^5.$$
Vậy phương trình đã cho có nghiệm $x = a - a^5,\; \forall a \in \mathbb{R}$.

**Bài toán 4.** Định $a$ để phương trình $\sqrt{a + \sqrt{a + \sin x}} = \sin x$ có nghiệm.

*Giải.* Ta có:
$$\sqrt{a + \sqrt{a + \sin x}} = \sin x \Leftrightarrow \begin{cases} t = \sin x \\ |t| \le 1 \\ \sqrt{a + \sqrt{a + t}} = t \end{cases} \Leftrightarrow \begin{cases} t = \sin x \\ 0 \le t \le 1 \\ \sqrt{a + t} = t^2 - a. \end{cases}$$
Phương trình đã cho có nghiệm khi và chỉ khi hệ:
$$\begin{cases} 0 \le t \le 1 \\ \sqrt{a + t} = t^2 - a \end{cases}$$
có nghiệm.
Xét hàm số $y(t) = t^2 - a$ với $0 \le t \le 1$. Ta có $y = t^2 - a \Leftrightarrow t^2 = y + a \Leftrightarrow t = \sqrt{y + a}$ (với $0 \le t \le 1$), nên ta có $y = \sqrt{t + a}$ là hàm số ngược của $y = t^2 - a$ trên đoạn $[0, 1]$.
Mặt khác $y(t) = t^2 - a$ với $0 \le t \le 1$ là đồng biến. Vì vậy:
$$\begin{cases} 0 \le t \le 1 \\ \sqrt{a + t} = t^2 - a \end{cases} \Leftrightarrow \begin{cases} 0 \le t \le 1 \\ t^2 - a = t \end{cases} \Leftrightarrow \begin{cases} 0 \le t \le 1 \\ a = t^2 - t. \end{cases} \qquad (*)$$
Nên phương trình đã cho có nghiệm khi và chỉ khi hệ $(*)$ có nghiệm $\Leftrightarrow \min_{[0,1]} f(t) \le a \le \max_{[0,1]} f(t)$ (với $f(t) = t^2 - t$) $\Leftrightarrow -\dfrac{1}{4} \le a \le 0$ (bạn đọc có thể tự kiểm tra bằng bảng biến thiên của $f(t) = t^2 - t$ trên $[0, 1]$).

## Bài tập tự luyện

Một số bài tập có thể giải được bằng phương pháp nêu trên:

- **Bài 5.** Định $a$ để phương trình $x^3 - a = \sqrt[3]{x + a}$ có 3 nghiệm phân biệt.
- **Bài 6.** Giải phương trình $5^x + \log_5(x + 1) = 1$.
- **Bài 7.** Cho $0 < a < 1/4$. Giải phương trình:
$$x^2 + 2a + \frac{1}{16} = -a + \sqrt{a^2 + x - \frac{1}{16}}.$$
- **Bài 8.** Định $a$ sao cho phương trình $\sqrt{3a + \sqrt{3a + 2x - x^2}} = 2x - x^2$ có nghiệm.

---
*Thông báo của Tòa soạn (tr. 24): Các lời giải dự thi Toán – Vật lí viết chung trên một tờ giấy chỉ được chấm một bài; mỗi bài cần ghi đầy đủ họ tên, lớp, trường, địa phương và ghi rõ số tạp chí ngoài bì thư. Kể từ tháng 3 năm 1998, trụ sở tòa soạn Tạp chí Toán học và Tuổi trẻ chuyển về 25 Hàn Thuyên, Hà Nội (ĐT: 04.8.262477).*
