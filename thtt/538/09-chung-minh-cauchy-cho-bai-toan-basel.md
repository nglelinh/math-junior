---
layout: thtt_article
title: "Chứng minh Cauchy cho bài toán Basel"
slug: "09-chung-minh-cauchy-cho-bai-toan-basel"
section: "Lịch sử toán học"
author: "Hoàng Ngự Huấn (GV Trường Đại học Mỏ – Địa chất Hà Nội)"
issue: 538
month: 4
year: 2022
magazine_pages: "37–42"
pages: "37–42"
lang: vi
permalink: /thtt/538/09-chung-minh-cauchy-cho-bai-toan-basel/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/photos/sec-lsth.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

Bài viết trình bày chứng minh chặt chẽ của Augustin-Louis Cauchy (1821) cho bài toán Basel kinh điển, đồng thời mở rộng phương pháp Cauchy để tính tổng chuỗi các nghịch đảo lũy thừa bậc bốn của các số tự nhiên mà không cần dùng khai triển tích vô hạn.

*Từ khóa:* Bài toán Basel, bài toán Basel tổng quát, số Bernoulli, tổng chuỗi vô hạn, Euler, Cauchy, tổng nghịch đảo bậc bốn của các số tự nhiên.

## 1. Bài toán Basel

Năm 1644, nhà toán học Ý Pietro Mengoli (1625–1686) lần đầu nêu bài toán tính tổng chuỗi nghịch đảo bình phương các số tự nhiên:
$$\sum_{n=1}^{\infty} \frac{1}{n^2} = 1 + \frac{1}{2^2} + \frac{1}{3^2} + \dots \quad (1).$$
Hai anh em nhà Bernoulli (Jakob và Johann) tại thành phố Basel (Thụy Sĩ) cũng nỗ lực nhưng chưa giải được, và bài toán mang tên *Bài toán Basel* từ năm 1704. Đến năm 1734–1735 tại Saint-Peterburg, Leonhard Euler (1707–1786) đã tìm ra kết quả nổi tiếng:
$$\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} \quad (2).$$

Euler so sánh khai triển chuỗi lũy thừa
$$\frac{\sin x}{x} = \sum_{n=0}^{\infty} (-1)^n \frac{x^{2n}}{(2n + 1)!} = 1 - \frac{x^2}{3!} + \frac{x^4}{5!} - \frac{x^6}{7!} + \dots$$
với tích vô hạn $\dfrac{\sin x}{x} = \prod_{n=1}^{\infty}\left(1 - \dfrac{x^2}{n^2 \pi^2}\right)$, rồi đồng nhất hệ số của $x^2$:
$$-\left(1 + \frac{1}{2^2} + \frac{1}{3^2} + \dots\right)\frac{1}{\pi^2} = -\frac{1}{3!}.$$
Bằng phương pháp tương tự, Euler còn tìm ra công thức tổng cho mọi số mũ chẵn $2k$:
$$\sum_{n=1}^{\infty} \frac{1}{n^{2k}} = \frac{(2\pi)^{2k}}{2(2k)!}|B_{2k}| \quad (3),$$
với $B_k$ là các số Bernoulli xác định qua $\dfrac{x}{e^x - 1} = \sum_{k=0}^{\infty} \dfrac{B_k}{k!}x^k$ ($B_0 = 1,\ B_1 = -\frac{1}{2},\ B_2 = \frac{1}{6},\ B_4 = -\frac{1}{30},\ B_6 = \frac{1}{42},\ \dots$). Đối với bài toán Basel tổng quát $\sum_{n=1}^{\infty} \dfrac{1}{n^m}\ (4)$ khi $m$ lẻ, tới nay vẫn chưa có biểu thức đóng theo $\pi$.

## 2. Chứng minh của Cauchy cho bài toán Basel

Trong tác phẩm *Cours d'analyse* (1821), Cauchy đưa ra một chứng minh hoàn toàn sơ cấp và chặt chẽ, xuất phát từ đẳng thức lượng giác với số tự nhiên chẵn $m$:
$$\frac{(m + 2)(m - 2)}{3!} = \frac{1}{\sin^2 \dfrac{2\pi}{2m}} + \frac{1}{\sin^2 \dfrac{4\pi}{2m}} + \dots + \frac{1}{\sin^2 \dfrac{(m - 2)\pi}{2m}} \quad (5).$$
Nhân hai vế của $(5)$ với $\dfrac{\pi^2}{m^2}$:
$$\frac{\pi^2}{6}\left(1 - \frac{4}{m^2}\right) = \frac{\left(\dfrac{\pi}{m}\right)^2}{\sin^2 \dfrac{\pi}{m}} + \frac{1}{4}\frac{\left(\dfrac{2\pi}{m}\right)^2}{\sin^2 \dfrac{2\pi}{m}} + \dots + \frac{1}{\left(\dfrac{m}{2} - 1\right)^2}\frac{\left(\dfrac{(m/2 - 1)\pi}{m}\right)^2}{\sin^2 \dfrac{(m/2 - 1)\pi}{m}} \quad (6).$$
Cho $m \to \infty$, vế trái tiến tới $\dfrac{\pi^2}{6}$, suy ra giới hạn của vế phải bằng $\dfrac{\pi^2}{6}\ (7)$. Để chứng minh giới hạn này chính bằng $\sum_{n=1}^{\infty} \dfrac{1}{n^2}\ (8)$, Cauchy chọn $n < \dfrac{m}{2}\ (11)$ và tách tổng $(6)$ thành hai phần: tổng $n$ số hạng đầu $(9)$ và phần đuôi từ $n + 1$ đến $\frac{m}{2} - 1\ (10)$.

Với $0 < x < \dfrac{\pi}{2}$, bất đẳng thức $1 < \dfrac{x}{\sin x} < \dfrac{1}{\cos x}\ (12)$ cho $1 < \dfrac{x^2}{\sin^2 x} < \dfrac{1}{\cos^2 x}$. Thay $x_k = \dfrac{k\pi}{m}\ (k = 1, \dots, n)$ và dùng $\cos^2 \dfrac{k\pi}{m} \ge \cos^2 \dfrac{n\pi}{m}$:
$$1 + \frac{1}{2^2} + \dots + \frac{1}{n^2} < \sum_{k=1}^{n} \frac{1}{k^2}\frac{(k\pi/m)^2}{\sin^2(k\pi/m)} < \frac{1 + \dfrac{1}{2^2} + \dots + \dfrac{1}{n^2}}{\cos^2 \dfrac{n\pi}{m}} \quad (13).$$
Do đó tổng $(9)$ bằng $\left(1 + \dfrac{1}{2^2} + \dots + \dfrac{1}{n^2}\right) M\!\left(1, \cos^{-2}\dfrac{n\pi}{m}\right)\ (14)$, với $M(a, b)$ ký hiệu một số thực nằm trong khoảng $(a, b)$.

Với phần đuôi $(10)$, dùng $0 < \dfrac{x}{\sin x} = \dfrac{x/2}{\sin(x/2)}\cdot\dfrac{1}{\cos(x/2)} < \dfrac{1}{\cos^2(\pi/4)} = 2$ trên $(0, \pi/2)$:
$$0 < \sum_{k=n+1}^{\frac{m}{2}-1} \frac{1}{k^2}\frac{(k\pi/m)^2}{\sin^2(k\pi/m)} < \sum_{k=n+1}^{\frac{m}{2}-1} \frac{4}{k^2} < \frac{4\left(\dfrac{m}{2} - n - 1\right)}{(n + 1)^2} < \frac{2m}{n^2}.$$
Viết lại $(6)$ thành:
$$\frac{\pi^2}{6} = \frac{2\pi^2}{3m^2} + \left(1 + \frac{1}{2^2} + \dots + \frac{1}{n^2}\right) M\!\left(1, \cos^{-2}\frac{n\pi}{m}\right) + \frac{2m}{n^2} M(0, 1) \quad (15).$$
Vì $1 + \dfrac{1}{2^2} + \dots + \dfrac{1}{n^2} < 2$ nên:
$$\left|\frac{\pi^2}{6} - \left(1 + \frac{1}{2^2} + \dots + \frac{1}{n^2}\right)\right| \le \frac{2\pi^2}{3m^2} + 2\tan^2\frac{n\pi}{m} + \frac{2m}{n^2} \quad (16).$$
Chọn $n = k^3,\ m = k^4$ (với $k > 2$ để $\frac{m}{2} > n$, hoặc theo Cauchy chọn $m = [n^\alpha] + 1$ với $1 < \alpha < 2$), vế phải của $(16)$ bị chặn bởi $\dfrac{2\pi^2}{3k^8} + 2\tan^2\dfrac{\pi}{k} + \dfrac{2}{k^2} \to 0$ khi $k \to \infty\ (17)$. Do dãy tổng riêng đơn điệu tăng, suy ra:
$$\lim_{n \to \infty} \left(1 + \frac{1}{2^2} + \dots + \frac{1}{n^2}\right) = \frac{\pi^2}{6} \quad (18).$$

### Chứng minh đẳng thức lượng giác $(5)$

Đặt $m = 2k$, dùng $\dfrac{1}{\sin^2 x} = 1 + \cot^2 x$, đẳng thức $(5)$ tương đương:
$$\frac{2(k + 1)(k - 1)}{3} = \sum_{s=1}^{k-1} \frac{1}{\sin^2\dfrac{s\pi}{2k}} \quad (19) \iff \frac{(2k - 1)(k - 1)}{3} = \sum_{s=1}^{k-1} \cot^2\frac{s\pi}{2k} \quad (20).$$
Từ khai triển $\sin 2kx = C_{2k}^1 \cos^{2k-1}x \sin x - C_{2k}^3 \cos^{2k-3}x \sin^3 x + \dots + (-1)^{k-1} C_{2k}^{2k-1} \cos x \sin^{2k-1} x$, chia hai vế cho $\sin^{2k}x \cot x$:
$$\frac{\sin 2kx}{\sin^{2k}x \cot x} = C_{2k}^1 (\cot^2 x)^{k-1} - C_{2k}^3 (\cot^2 x)^{k-2} + \dots + (-1)^{k-1} C_{2k}^{2k-1}.$$
Tại $x_s = \dfrac{s\pi}{2k}\ (s = 1, 2, \dots, k - 1)$, vế trái bằng $0$, nên $k - 1$ số phân biệt $\cot^2 \dfrac{s\pi}{2k}$ là toàn bộ nghiệm của đa thức bậc $k - 1$:
$$P_{k-1}(x) = x^{k-1} - \frac{C_{2k}^3}{C_{2k}^1} x^{k-2} + \dots + (-1)^{k-1}\frac{C_{2k}^{2k-1}}{C_{2k}^1} = 0 \quad (21).$$
Theo định lý Viète, tổng các nghiệm bằng $\dfrac{C_{2k}^3}{C_{2k}^1} = \dfrac{(2k - 1)(k - 1)}{3}$, chứng minh xong $(20)$.

## 3. Mở rộng phương pháp Cauchy cho tổng nghịch đảo bậc bốn

Bình phương hai vế của $(19)$ và nhân với $\left(\dfrac{\pi}{2k}\right)^4$, rồi dùng $\dfrac{1}{\sin^2\alpha} = 1 + \cot^2\alpha$:
$$\sum_{n=1}^{k-1} \frac{\left(\dfrac{n\pi}{2k}\right)^4}{n^4 \sin^4\dfrac{n\pi}{2k}} = \frac{4(k^2 - 1)^2}{9}\left(\frac{\pi}{2k}\right)^4 - \left(\frac{\pi}{2k}\right)^4(k^2 - 3k + 2) - 2\sum_{n=1}^{k-2}\sum_{p=n+1}^{k-1}\left(\frac{\pi}{2k}\right)^4\!\left(\cot^2\frac{n\pi}{2k} + \cot^2\frac{p\pi}{2k}\right) - 2\sum_{n=1}^{k-2}\sum_{p=n+1}^{k-1}\left(\frac{\pi}{2k}\right)^4\cot^2\frac{n\pi}{2k}\cot^2\frac{p\pi}{2k}.$$
Theo định lý Viète cho đa thức $(21)$:
$$\sum_{n=1}^{k-2}\sum_{p=n+1}^{k-1} \cot^2\frac{n\pi}{2k}\cot^2\frac{p\pi}{2k} = \frac{C_{2k}^5}{C_{2k}^1} = \frac{(k - 1)(k - 2)(2k - 1)(2k - 3)}{30}.$$
Ngoài ra, từ $(20)$ ta có $0 < \sum_{n=1}^{k-2}\sum_{p=n+1}^{k-1}\left(\cot^2\dfrac{n\pi}{2k} + \cot^2\dfrac{p\pi}{2k}\right) < \dfrac{2k(2k - 1)(k - 1)}{3} = O(k^3)$, nên khi nhân với $\left(\dfrac{\pi}{2k}\right)^4$ sẽ tiến về $0$ khi $k \to \infty$. Do đó:
$$\lim_{k \to \infty} \sum_{n=1}^{k-1} \frac{\left(\dfrac{n\pi}{2k}\right)^4}{n^4 \sin^4\dfrac{n\pi}{2k}} = \frac{\pi^4}{36} - \frac{\pi^4}{2 \cdot 30} = \frac{\pi^4}{90}.$$
Lập luận hoàn toàn tương tự bước tính giới hạn $(8)$, ta suy ra:
$$\sum_{n=1}^{\infty} \frac{1}{n^4} = 1 + \frac{1}{2^4} + \frac{1}{3^4} + \dots = \frac{\pi^4}{90}.$$

## Tài liệu tham khảo

1. Stillwell J., *Mathematics and Its History*, 3rd ed., Springer, 2010.
2. Euler L., *"De summis serierum reciprocarum"*, Commentarii academiae scientorum Petropolitanae, 7 (1734/35) 1740, pp. 123–134.
3. Euler L., *Differentsialnoe ischislenie* (Differential calculus), Moscow–Leningrad, 1949.
4. Euler L., *Vvedenie v analiz beskonechnykh*, Vol. 1, Moscow, 1961.
5. Bernoulli J., *Ars Conjectandi*, Basel, 1713.
6. Kudryavtsev V. A., *Summirovanie stepeney chisel naturalnogo ryada i chisla Bernoulli*, Moscow–Leningrad, 1936.
7. Cauchy A. L., *Cours d'analyse de l'École royale polytechnique, 1re partie: Analyse algébrique*, Paris, 1821.
8. Bradley R. E., Sandifer C. E., *Cauchy's Cours d'analyse: An Annotated Translation*, Springer, 2009.
