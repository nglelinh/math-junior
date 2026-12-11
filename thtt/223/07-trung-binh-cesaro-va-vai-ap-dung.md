---
layout: thtt_article
title: "Trung bình Césaro và vài áp dụng trong việc tìm giới hạn của dãy số"
slug: "07-trung-binh-cesaro-va-vai-ap-dung"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Quang Ánh (TP Hồ Chí Minh)"
issue: 223
month: "01"
year: 1996
magazine_pages: "16"
pages: "16"
lang: vi
permalink: /thtt/223/07-trung-binh-cesaro-va-vai-ap-dung/
---

Ngoài các phương pháp thông thường đã được giảng dạy trong trường phổ thông, dưới đây là một phương pháp khá hữu hiệu để tìm giới hạn của một dãy số, giúp thêm phương tiện cho các học sinh lớp chuyên, chọn cấp 3.

## 1) Trung bình Césaro của một dãy số

### 1. Định nghĩa
Cho dãy số $(u_n)$. Đặt:
$$v_n = \frac{u_1 + u_2 + \ldots + u_n}{n}.$$
Dãy số $(v_n)$ gọi là *dãy số trung bình Césaro* của dãy số $(u_n)$.

### 2. Định lí
*Nếu dãy số $(u_n)$ hội tụ đến $l$ thì dãy số $(v_n)$ cũng hội tụ đến $l$.*

**Chứng minh.** $(u_n)$ tiến tới $l$ nên:
$$\forall \varepsilon > 0 : \exists\, n_0 \in \mathbb{N} : n \ge n_0 \Rightarrow |u_n - l| < \varepsilon.$$

Hiệu $v_n - l$ có thể viết:
$$v_n - l = \frac{(u_1 + u_2 + \ldots + u_{n_0}) + (u_{n_0+1} + \ldots + u_n) - nl}{n}$$
$$= \frac{(u_1 - l) + (u_2 - l) + \ldots + (u_{n_0} - l)}{n} + \frac{(u_{n_0+1} - l) + \ldots + (u_n - l)}{n} = a_n + b_n,$$
với:
$$a_n = \frac{A}{n} \quad \big(A = (u_1 - l) + \ldots + (u_{n_0} - l)\big), \qquad b_n = \frac{(u_{n_0+1} - l) + \ldots + (u_n - l)}{n}.$$

Hiển nhiên là:
$$\lim_{n\to+\infty} a_n = 0 \qquad \text{và} \qquad |b_n| \le \frac{(n - n_0)\varepsilon}{n} < \varepsilon \Rightarrow \lim_{n\to+\infty} b_n = 0.$$

Vậy $\displaystyle\lim_{n\to+\infty} (v_n - l) = 0 \Leftrightarrow \lim_{n\to+\infty} v_n = l$.

---

## 2) Áp dụng để giải một số bài tập

### Bài 1
Cho dãy số $(u_n)$ định bởi:
$$u_n = \frac{1}{n} + \frac{1}{2n} + \ldots + \frac{1}{n^2}.$$
Xét tính hội tụ của $(u_n)$.

**Giải.**
$$u_n = \frac{\dfrac{1}{1} + \dfrac{1}{2} + \ldots + \dfrac{1}{n}}{n}.$$
Như vậy dãy số $(u_n)$ là trung bình Césaro của dãy số $\left(\dfrac{1}{n}\right)$, mà $\displaystyle\lim_{n\to+\infty} \frac{1}{n} = 0$ nên $\displaystyle\lim_{n\to+\infty} u_n = 0$.

### Bài 2
Xét tính hội tụ của dãy số $(u_n)$ định bởi:
$$u_n = \prod_{k=1}^{n} \left(1 + \frac{2}{k}\right)^{k/n}.$$

**Giải.** Ta có:
$$\ln u_n = \frac{1}{n}\sum_{k=1}^{n} \ln\left(1 + \frac{2}{k}\right)^k.$$

Dãy số $(\ln u_n)$ là trung bình Césaro của dãy số $\left(\ln\left(1 + \dfrac{2}{n}\right)^n\right)$.

Mà $\displaystyle\lim_{n\to+\infty} \left(1 + \frac{2}{n}\right)^n = e^2 \Rightarrow \lim_{n\to+\infty} \ln\left(1 + \frac{2}{n}\right)^n = 2$.

Từ đó suy ra: $\displaystyle\lim_{n\to+\infty} \ln u_n = 2 \Rightarrow \lim_{n\to+\infty} u_n = e^2$.

### Bài 3
$(u_n)$ là một dãy số sao cho $\displaystyle\lim_{n\to+\infty} (u_{n+1} - u_n) = l$. Chứng minh: $\displaystyle\lim_{n\to+\infty} \frac{u_n}{n} = l$.

**Giải.** Đặt $v_n = u_n - u_{n-1}$ ($n \ge 1$). Ta có:
$$v_1 + v_2 + \ldots + v_n = (u_1 - u_0) + (u_2 - u_1) + \ldots + (u_n - u_{n-1}) = u_n - u_0.$$

Do đó:
$$\frac{u_n}{n} = \frac{v_1 + v_2 + \ldots + v_n}{n} + \frac{u_0}{n}.$$

Theo giả thiết dãy số $(v_n)$ hội tụ đến $l$ và vì $\dfrac{u_0}{n} \to 0$ cho nên $\displaystyle\lim_{n\to+\infty} \frac{u_n}{n} = l$.

### Bài 4
1) $(u_n)$ là một dãy số dương. Giả sử $\left(\dfrac{u_{n+1}}{u_n}\right) \to l > 0$ khi $n \to +\infty$; hãy chứng minh: $\displaystyle\lim_{n\to+\infty} \sqrt[n]{u_n} = l$.
2) Áp dụng: Tính $\displaystyle\lim_{n\to+\infty} \sqrt[n]{C_{2n}^n}$ ($n \ge 1$).

**Giải.**
1) Đặt $t_n = \ln u_{n+1} - \ln u_n = \ln\left(\dfrac{u_{n+1}}{u_n}\right)$. Ta có:
$$s_n = \frac{t_0 + t_1 + \ldots + t_{n-1}}{n} = \frac{(\ln u_1 - \ln u_0) + (\ln u_2 - \ln u_1) + \ldots + (\ln u_n - \ln u_{n-1})}{n} = \frac{\ln u_n - \ln u_0}{n}.$$

Do giả thiết $(t_n) \to \ln l$ nên $(s_n) \to \ln l$. Suy ra:
$$\lim_{n\to+\infty} \frac{\ln u_n}{n} = \ln l \Leftrightarrow \lim_{n\to+\infty} \ln\sqrt[n]{u_n} = \ln l \Leftrightarrow \lim_{n\to+\infty} \sqrt[n]{u_n} = l.$$

2) Áp dụng: $u_n = \sqrt[n]{C_{2n}^n}$ ($n \ge 1$). Đặt $W_n = C_{2n}^n = \dfrac{(2n)!}{(n!)^2}$. Thế thì:
$$\frac{W_{n+1}}{W_n} = \frac{\dfrac{(2n + 2)!}{[(n + 1)!]^2}}{\dfrac{(2n)!}{(n!)^2}} = \frac{(2n + 2)(2n + 1)}{(n + 1)^2}.$$

Ta thấy $\displaystyle\lim_{n\to+\infty} \frac{W_{n+1}}{W_n} = 4$, cho nên $\displaystyle\lim_{n\to+\infty} \sqrt[n]{W_n} = 4$. Tóm lại $\displaystyle\lim_{n\to+\infty} u_n = \lim_{n\to+\infty} \sqrt[n]{C_{2n}^n} = 4$.

---

Trên đây là một số thí dụ để bạn đọc thấy cách áp dụng định lí hội tụ của dãy số theo cách Césaro. Áp dụng rất đơn giản và đến kết quả khá nhanh. Các bạn thử áp dụng trong các trường hợp khác sau đây xem sao.

## Bài tập đề nghị

1. Nếu dãy số $(u_n)$ sao cho $\displaystyle\lim_{n\to+\infty} (u_{n+1} - u_n) = l$ thì hãy chứng minh: $\displaystyle\lim_{n\to+\infty} \frac{u_n}{n} = l$.
2. Nếu dãy số dương $(u_n)$ sao cho $\displaystyle\lim_{n\to+\infty} u_n = l$ thì hãy chứng minh: $\displaystyle\lim_{n\to+\infty} \sqrt[n]{u_1 u_2 \ldots u_n} = l$.
3. Khảo sát sự hội tụ của dãy số $(u_n)$ định bởi: $u_n = \sqrt[n]{n^3 + n^2 - 1}$.
