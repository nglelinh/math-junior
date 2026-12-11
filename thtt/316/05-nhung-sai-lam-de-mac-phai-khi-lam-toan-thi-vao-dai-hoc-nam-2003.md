---
layout: thtt_article
title: "Những sai lầm dễ mắc phải khi làm toán thi vào Đại học năm 2003"
slug: "05-nhung-sai-lam-de-mac-phai-khi-lam-toan-thi-vao-dai-hoc-nam-2003"
section: "Chuẩn bị thi vào đại học"
author: "Bùi Quang Trường (ĐHXD Hà Nội)"
issue: 316
month: "10"
year: 2003
magazine_pages: "6–7, tiếp tr. 9"
pages: "6–7, tiếp tr. 9"
lang: vi
permalink: /thtt/316/05-nhung-sai-lam-de-mac-phai-khi-lam-toan-thi-vao-dai-hoc-nam-2003/
---

Kì thi tuyển sinh vào Đại học và Cao đẳng năm 2003 đã khép lại. Người đạt điểm chuẩn đã được gọi nhập học, người chưa đủ điểm chuẩn nếu định thi tiếp lặng lẽ xem lại mình, cố gắng tìm ra những sai lầm để sửa chữa. Tôi viết bài này, hi vọng cùng các bạn tìm ra các thiếu sót khi giải các đề Toán khối A, B, D vào các trường Đại học năm nay.

### I. Khảo sát hàm số và tìm điều kiện có nghiệm phương trình

Đây là những câu hỏi cơ bản, đơn giản nhưng vẫn có thí sinh mắc lỗi.

**1.1. Đề:** *Tìm $m$ để đường thẳng $y = mx + 2 - 2m$ cắt đồ thị của hàm số $y = \dfrac{x^2 - 2x + 4}{x - 2}$ tại hai điểm phân biệt.*

*Phân tích.* Sai lầm mà một số thí sinh mắc phải ở đây là xét phương trình (PT) hoành độ giao điểm
$$\frac{x^2 - 2x + 4}{x - 2} = mx + 2 - 2m \iff \begin{cases} x \ne 2 \\ (m - 1)x^2 - 4(m - 1)x + 4m - 8 = 0 \quad (1) \end{cases}$$
thiếu điều kiện (ĐK) hệ số của $x^2$ khác $0$ ($m \ne 1$) hoặc thiếu ĐK $\Delta' = 4(m - 1) > 0$ để PT $(1)$ có 2 nghiệm phân biệt. Trong bài toán khác, nếu đã sử dụng định lí đảo về dấu của tam thức bậc hai $af(\alpha) < 0$ thì đương nhiên đã có $\Delta > 0$ (nếu cứ nêu ĐK $\Delta > 0$ thì không sai nhưng thừa). Đối với đề thi cho khối A thí sinh cũng mắc sai lầm tương tự trên.

**1.2. Đề:** *Tìm $m$ để đồ thị hàm số $y = x^3 - 3x^2 + m$ có hai điểm phân biệt đối xứng nhau qua gốc tọa độ.*

*Phân tích.* Nếu $A(x_0, y_0)$ là một điểm thuộc đồ thị thì $y_0 = y(x_0)$. Điểm $B$ đối xứng với $A$ qua gốc tọa độ nên $B(-x_0, -y_0)$. Vì $B$ thuộc đồ thị đã cho nên $-y_0 = y(-x_0)$. Do đó
$$-y(x_0) = y(-x_0) \iff -(x_0^3 - 3x_0^2 + m) = (-x_0)^3 - 3(-x_0)^2 + m \iff m = 3x_0^2.$$
Một số thí sinh quên ĐK $x_0 \ne 0$ (vì $A, B$ phân biệt) nên đưa ra đáp số $m \ge 0$ mà thực ra đáp số cần tìm là $m > 0$.

### II. Phương trình lượng giác

Năm 2002 và năm nay các đề thi Toán khối A, B, D của Bộ GD và ĐT đều yêu cầu giải PT lượng giác. Sai lầm khi giải loại toán này là khá nhiều, chủ yếu là không đặt điều kiện để PT ban đầu có nghĩa, dẫn đến lấy nghiệm không thỏa mãn đề bài.

**2.1. Đề:** *Giải PT:*
$$\cot x - \tan x + 4\sin 2x = \frac{2}{\sin 2x} \quad \text{(khối B)} \qquad (2)$$

*Phân tích.* ĐK: $\sin x \ne 0, \cos x \ne 0, \sin 2x \ne 0 \implies x \ne \dfrac{k\pi}{2}$ ($k \in \mathbb{Z}$).

Ta có
$$(2) \iff \frac{\cos^2 x - \sin^2 x}{\sin x \cos x} + 4\sin 2x = \frac{2}{\sin 2x} \iff \frac{\cos 2x}{\sin 2x} + 2\sin 2x = \frac{1}{\sin 2x}$$
$$\iff \cos 2x + 2\sin^2 2x = 1 \quad (\text{vì } \sin 2x \ne 0) \iff 2\cos^2 2x - \cos 2x - 1 = 0.$$
PT này có 2 nghiệm: $\cos 2x = 1$ và $\cos 2x = -\dfrac{1}{2}$.

Một số thí sinh không loại bỏ $\cos 2x = 1$ (lúc đó $\sin 2x = 0$, trái ĐK). Còn lại $\cos 2x = -\dfrac{1}{2} \iff x = \pm\dfrac{\pi}{3} + k\pi$ ($k \in \mathbb{Z}$).

Nếu giải cách khác: đặt $\tan x = t$ thì sau khi biến đổi được $(2) \iff 2t^2(t^2 - 3) = 0$. Sai lầm ở đây là không chú ý loại bỏ $t = \tan x = 0$ theo ĐK đã đặt. Đúng ra chỉ còn giải $\tan^2 x = 3 \iff x = \pm\dfrac{\pi}{3} + k\pi$ ($k \in \mathbb{Z}$).

**2.2. Đề:** *Giải PT:*
$$\sin^2\!\left(\frac{x}{2} - \frac{\pi}{4}\right)\tan^2 x - \cos^2\frac{x}{2} = 0 \quad \text{(khối D)} \qquad (3)$$

*Phân tích.* ĐK: $\cos x \ne 0 \implies x \ne \dfrac{\pi}{2} + k\pi$ ($k \in \mathbb{Z}$).

Chú ý rằng $2\sin^2\!\left(\dfrac{x}{2} - \dfrac{\pi}{4}\right) = 1 - \cos\!\left(x - \dfrac{\pi}{2}\right) = 1 - \sin x$.

Ta có
$$(3) \iff \frac{1 - \sin x}{2}\cdot\frac{\sin^2 x}{\cos^2 x} - \frac{1 + \cos x}{2} = 0$$
$$\iff \sin^2 x - \cos^2 x - (\sin^3 x + \cos^3 x) = 0$$
$$\iff (\sin x + \cos x)(\sin x - \cos x - 1 + \sin x\cos x) = 0$$
$$\iff (\sin x + \cos x)(\cos x + 1)(\sin x - 1) = 0.$$

Giải các PT: $\tan x = -1$, $\cos x = -1$, $\sin x = 1$ được các nghiệm $x = -\dfrac{\pi}{4} + k\pi$, $x = \pi + 2k\pi$, $x = \dfrac{\pi}{2} + 2k\pi$ ($k \in \mathbb{Z}$). Một số thí sinh không loại bỏ nghiệm $x = \dfrac{\pi}{2} + 2k\pi$ (trái với ĐK đặt ra).

### III. Phương trình, bất phương trình mũ và lôgarit

Mảng toán này chỉ có một bài cho khối D. Ở khối A và B: không có.

**3.1. Đề:** *Giải PT:*
$$2^{x^2 - x} - 2^{2 + x - x^2} = 3 \quad \text{(khối D)} \qquad (4)$$

*Phân tích.* Đặt ẩn phụ $t = 2^{x^2 - x}$ thì $(4) \iff t - \dfrac{4}{t} = 3 \iff t^2 - 3t - 4 = 0$. PT này có 2 nghiệm $t_1 = 4$, $t_2 = -1$. Vì $t = 2^{x^2 - x}$ luôn luôn dương nên nghiệm $t_2$ bị loại và $(4) \iff 2^{x^2 - x} = 4 \iff x^2 - x = 2 \iff x_1 = 2$ và $x_2 = -1$.

Nhiều thí sinh cho rằng khi đặt ẩn phụ $t$ thì cần phải đặt ĐK $t > 0$ vì $t$ là hàm số mũ. Chú ý rằng mục đích của việc đặt điều kiện là để làm cho PT có nghĩa (và xác định duy nhất khi đặt ẩn phụ). Đặt ĐK $t > 0$ trong bài giải trên không phải là yêu cầu của việc giải toán, hơn nữa người giải tự ý đặt ĐK này sẽ dễ gây nhầm lẫn như trong bài toán có tham số sau đây:

**BT.** *Tìm $m$ để PT $2^{x^2 - x} - 2^{2 + x - x^2} = m$ $(5)$ có nghiệm.*

Ta thấy $x^2 - x = \left(x - \dfrac{1}{2}\right)^2 - \dfrac{1}{4} \ge -\dfrac{1}{4}$ nên $t = 2^{x^2 - x} \ge \dfrac{1}{\sqrt[4]{2}}$. Như vậy PT $(5)$ tương đương với PT $t - \dfrac{4}{t} = m$ với $t \ge \dfrac{1}{\sqrt[4]{2}}$. Rõ ràng bài toán này khác với bài toán tìm $m$ để PT $t - \dfrac{4}{t} = m$ có nghiệm $t > 0$. Tóm lại trong *bài toán có tham số khi đặt ẩn phụ thì ta phải tìm miền giá trị chính xác cho ẩn phụ đó*.

### IV. Hệ phương trình đại số

**4.1. Đề:** *Giải hệ PT (khối A):*
$$\begin{cases} x - \dfrac{1}{x} = y - \dfrac{1}{y} & (6) \\ 2y = x^3 + 1 \end{cases}$$

*Phân tích.* Sai lầm trước hết là cho rằng $(6) \iff x = y$ (??). Thực ra $(6) \iff x - y + \dfrac{1}{y} - \dfrac{1}{x} = 0$. Như vậy $x = y$ chỉ là ĐK cần để có $(6)$. Đúng ra:
$$(6) \iff x - y + \frac{x - y}{xy} = 0 \iff \left[\begin{array}{l} x = y \\ 1 + \dfrac{1}{xy} = 0. \end{array}\right.$$
Để giải tiếp ta thay từng hệ thức này vào PT thứ hai của hệ PT.

Sai lầm thứ hai xảy ra khi giải PT $x^3 - 2x + 1 = 0$. Một số thí sinh cho rằng $a + b + c = 0$ thì $x_1 = 1$, $x_2 = \dfrac{c}{a}$ (điều này chỉ đúng với PT bậc hai $ax^2 + bx + c = 0$ ($a \ne 0$)). Với PT đại số (bậc tùy ý) nếu tổng các hệ số bằng không thì PT chắc chắn có 1 nghiệm bằng $1$, ngoài ra có thể còn nghiệm khác. Để tìm các nghiệm khác cần phân tích đa thức đó ra thừa số bằng cách thực hiện phép chia đa thức cho $(x - 1)$.

Sai lầm thứ ba xảy ra khi có thí sinh cho rằng PT $x^2 + x + 2 = 0$ vô nghiệm nên $x^4 + x + 2 = 0$ cũng vô nghiệm (!). Đúng là PT $x^4 + x + 2 = 0$ vô nghiệm nhưng phải lập luận như sau:
$$x^4 + x + 2 = (x^4 - 2x^2 + 1) + x^2 + \left(x^2 + x + \frac{1}{4}\right) + \frac{3}{4} = (x^2 - 1)^2 + x^2 + \left(x + \frac{1}{2}\right)^2 + \frac{3}{4} > 0.$$

**4.2. Đề:** *Giải hệ PT (khối B):*
$$\begin{cases} 3y = \dfrac{y^2 + 2}{x^2} \\ 3x = \dfrac{x^2 + 2}{y^2} \end{cases}$$

*Phân tích.* ĐK: $x \ne 0, y \ne 0$. Đây là hệ PT đối xứng loại II *(khi thay $x$ bởi $y$ và $y$ bởi $x$ thì PT nọ chuyển thành PT kia)*. Sự đối xứng của $x$ và $y$ trong hệ có thể dẫn đến ngộ nhận là luôn có $x = y$. Từ đó thấy hệ tương đương với
$$\begin{cases} 3x = \dfrac{x^2 + 2}{y^2} \\ x = y \end{cases} \quad (?)$$
và rút ra hệ có nghiệm duy nhất $x = y = 1$. Kết luận này đúng nhưng quá trình giải không đúng.

Hệ PT đối xứng loại II có cách giải đặc trưng là trừ hai vế của hai PT (sau đó, nếu cần thiết lại cộng hai vế của hai PT đó). Một cách giải đúng là: Trừ vế theo vế hai PT thuộc hệ đã cho (trước đó làm mất mẫu thức) được:
$$\begin{cases} x, y > 0 \\ 3x^2 y = y^2 + 2 & (7) \\ 3y^2 x = x^2 + 2 & (8) \end{cases} \iff \begin{cases} x, y > 0 \\ (x - y)(3xy + x + y) = 0 \\ 3x^2 y = y^2 + 2 \end{cases}$$
$$\iff \begin{cases} x = y > 0 \\ 3x^2 y = y^2 + 2 \end{cases} \iff \begin{cases} x = y > 0 \\ (x - 1)(3x^2 + 2x + 2) = 0 \end{cases} \iff x = y = 1.$$

*Cách giải khác:* Lấy $(7)$ chia cho $(8)$ theo từng vế được $\dfrac{x}{y} = \dfrac{y^2 + 2}{x^2 + 2}$. Do vai trò của $x$ và $y$ như nhau không mất tính tổng quát giả sử $0 < x \le y$ thì $\dfrac{x}{y} \ge \dfrac{y^2 + 2}{y^2 + 2} = 1 \implies x \ge y$. Vậy $x = y$, suy ra $x = y = 1$.

*(Kì sau đăng tiếp)*
