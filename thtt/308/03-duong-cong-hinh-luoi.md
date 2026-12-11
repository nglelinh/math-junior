---
layout: thtt_article
title: "Đường cong hình lưới"
slug: "03-duong-cong-hinh-luoi"
section: "Toán học sơ cấp"
author: "Trần Đình Viện (Hà Nội)"
issue: 308
month: "02"
year: 2003
magazine_pages: "3, Bìa 1 & Bìa 3"
pages: "3, Bìa 1, Bìa 3"
lang: vi
permalink: /thtt/308/03-duong-cong-hinh-luoi/
---

### 1. Phương trình

Trong THTT số 305 ra 11/2002 chúng tôi đã giới thiệu với các bạn đường cong *Hình hoa nhiều cánh*. Từ đường cong có phương trình $\begin{cases} x = \sin 2t \\ y = \cos 3t \end{cases}$ trong cuốn *GÉOMÉTRIE CINÉMATIQUE* của G. Flory & A. Warusfel mà tác giả gọi là *courbe textile*, chúng tôi mở rộng việc khảo sát sang trường hợp tổng quát $\begin{cases} x = \sin nt \\ y = \cos(n + 1)t \end{cases}$ và xin giới thiệu cùng các bạn.

Trong mặt phẳng tọa độ Đềcác vuông góc $Oxy$ đường cong có phương trình:
$$\begin{cases} x = a\sin(nt) \\ y = b\cos(n + 1)t \end{cases} \qquad (\text{I})$$
trong đó $a, b$ là các hằng số dương tùy ý, $n$ là số tự nhiên khác 0 có hình dạng một tấm lưới nên gọi là *đường cong hình lưới*.

Để đơn giản ta cho $a = b = 1$.

Xét ý nghĩa vật lí, ta xem $(\text{I})$ là phương trình (PT) của một chuyển động trong mặt phẳng, tổng hợp của hai chuyển động hình sin lệch pha có phương vuông góc với nhau: chuyển động ngang theo phương trục hoành có chu kì $\dfrac{2\pi}{n}$, chuyển động dọc theo phương trục tung có chu kì $\dfrac{2\pi}{n + 1}$. Chuyển động tổng hợp có chu kì $2\pi$.

### 2. Các trường hợp đặc biệt

a) Với $n = 1$, phương trình $(\text{I})$ có dạng:
$$\begin{cases} x = \sin t \\ y = \cos 2t. \end{cases} \qquad (\text{II})$$
Dễ dàng thấy rằng quỹ đạo (QĐ) của chuyển động có PT $(\text{II})$ là một phần của parabol:
$$\begin{cases} y = 1 - 2x^2 \\ -1 \le x \le 1. \end{cases} \qquad (\text{III})$$
Xét chuyển động trong một chu kì, chẳng hạn $\dfrac{\pi}{2} \le t \le \dfrac{5\pi}{2}$, xuất phát từ điểm $A(1; -1)$ ứng với thời điểm $t = \dfrac{\pi}{2}$, điểm chuyển động dọc theo parabol $(\text{III})$ đến điểm $B(-1; -1)$ ứng với $t = \dfrac{3\pi}{2}$ (được nửa chu kì) rồi theo đường cũ quay về $A$ ứng với thời điểm cuối chu kì $t = \dfrac{5\pi}{2}$.

b) Với $n = 2$, phương trình $(\text{I})$ có dạng:
$$\begin{cases} x = \sin 2t \\ y = \cos 3t. \end{cases} \qquad (\text{IV})$$
Xét chuyển động trong chu kì $[0; 2\pi]$, xuất phát từ điểm $A(0; 1)$ ($t = 0$) điểm chuyển động trên QĐ đến điểm $B(0; -1)$ ($t = \pi$), tiếp tục chuyển động trở về $A$ ứng với thời điểm $t = 2\pi$ theo một chu trình khép kín (khác với trường hợp trên, điểm chuyển động từ $B$ về $A$ không quay về theo lối cũ). Quỹ đạo có 7 điểm tự cắt.

### 3. Trường hợp tổng quát

Trong phạm vi chương trình Toán THPT chúng ta có thể chứng minh được các đặc điểm sau đây của đường cong hình lưới:

a) **Với $n$ lẻ:** QĐ là đường cong không khép kín theo nghĩa điểm chuyển động xuất phát từ $A(1; -1)$ tại thời điểm đầu chu kì $\left(t = \dfrac{\pi}{2}\right)$ trên QĐ đến điểm $B(-1; -1)$ ứng với thời điểm giữa chu kì $\left(t = \dfrac{3\pi}{2}\right)$ rồi quay về $A$ ứng với thời điểm cuối chu kì $\left(t = \dfrac{5\pi}{2}\right)$ theo lối cũ.
- QĐ là đường cong nhận $Oy$ làm trục đối xứng.
- Số điểm tự cắt (hoặc nút lưới) là:
$$S_n = \frac{n(n - 1)}{2} \qquad \text{(Xem bìa 3).}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/photos/duong-cong-hinh-luoi-n-le.webp' | relative_url }}" alt="Đường cong hình lưới với n lẻ (Bìa 3)">
  <figcaption>Đường cong hình lưới với $n$ lẻ ($n = 1, 3, 5, 7, 9, 11$): lưới không kín, số mắt lưới $S_n = \dfrac{n(n - 1)}{2}$ (Bìa 3)</figcaption>
</figure>

b) **Với $n$ chẵn:** QĐ là đường cong khép kín, xuất phát từ $A(0; 1)$ tại thời điểm đầu chu kì ($t = 0$) chuyển động trên QĐ đến $B(0; -1)$ tại thời điểm giữa chu kì ($t = \pi$) rồi từ đó quay về điểm xuất phát $A$ ($t = 2\pi$) không theo lối cũ.
- QĐ là đường cong nhận hai trục tọa độ $Ox, Oy$ làm các trục đối xứng, suy ra $O$ là tâm đối xứng.
- Số điểm tự cắt (hoặc nút lưới) là:
$$S_n = 2n^2 - 1 \qquad \text{(Xem bìa 1).}$$
