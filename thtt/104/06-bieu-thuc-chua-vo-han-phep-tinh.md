---
layout: thtt_article
title: "Về biểu thức chứa vô hạn phép tính"
slug: "06-bieu-thuc-chua-vo-han-phep-tinh"
section: "Tìm hiểu sâu thêm Toán học phổ thông"
author: "Phan Đức Thành"
issue: 104
month: 10
year: 1978
magazine_pages: "12–14"
lang: vi
permalink: /thtt/104/06-bieu-thuc-chua-vo-han-phep-tinh/
---

Trong Toán học ta thường gặp những biểu thức chứa một số vô hạn các phép tính. Khi gặp các biểu thức như vậy việc trước tiên là cần phải định nghĩa rõ ràng phép toán chứa trong biểu thức đó.

Chẳng hạn cần tìm tổng của một số vô hạn các số hạng

$$a_1 + a_2 + \dots + a_n + \dots \tag{1}$$

Khái niệm giới hạn của dãy cho phép ta xây dựng được khái niệm tổng của chuỗi $(1)$. Cụ thể là: nếu tồn tại giới hạn của dãy các tổng riêng

$$x_n = a_1 + a_2 + \dots + a_n$$

thì ta bảo rằng chuỗi $(1)$ hội tụ và giới hạn tìm được gọi là tổng của chuỗi đã cho.

Khái niệm giới hạn cũng cho phép ta khả năng tạo nên ý nghĩa của các biểu thức chứa một số vô hạn các phép tính. Chẳng hạn:

$$A = \sqrt{2 + \sqrt{2 + \sqrt{2 + \dots}}} \tag{2}$$

$$B = \sqrt{3\sqrt{3\sqrt{3\dots}}} \tag{3}$$

$$C = \sqrt{3\sqrt{5\sqrt{3\sqrt{5\dots}}}} \tag{4}$$

Cụ thể là đối với biểu thức $(2)$ ta hãy xét dãy

$$x_1 = \sqrt{2}, \qquad x_2 = \sqrt{2 + \sqrt{2}}, \qquad x_3 = \sqrt{2 + \sqrt{2 + \sqrt{2}}}, \dots$$

và chúng ta hiểu biểu thức $(2)$ như giới hạn của dãy $x_n$:

$$A = \lim_{n \to \infty} x_n.$$

Dễ dàng chứng minh được rằng (xem bài tập số 391 của *Tuyển tập những bài toán sơ cấp tập 1* của Phan Đức Chính và các tác giả khác) $x_n$ là một dãy tăng ngặt và bị chặn trên (chẳng hạn bởi $\sqrt{2} + 1$). Do đó dãy $x_n$ có giới hạn khi $n \to \infty$.

Rõ ràng với $n \ge 1$ ta có

$$x_{n+1} = \sqrt{2 + x_n} \quad \text{hay} \quad x_{n+1}^2 = 2 + x_n.$$

Cho $n \to \infty$ ta được $A^2 = 2 + A$. Vì $A \ge 0$ nên ta tìm được $A = 2$.

Tương tự ta hiểu $B$ là giới hạn của dãy $x_n$, trong đó

$$x_n = \underbrace{\sqrt{3\sqrt{3\dots\sqrt{3}}}}_{n\text{ căn}}.$$

Ta sẽ chứng minh rằng $B$ thực sự tồn tại. Thực vậy

$$x_n = 3^{1/2} \cdot 3^{1/4} \cdots 3^{1/2^n} = 3^{1/2 + 1/4 + \dots + 1/2^n}.$$

Do tính liên tục của hàm $y = 3^x$ nên

$$B = \lim_{n \to \infty} x_n = 3^{\lim_{n \to \infty}(1/2 + \dots + 1/2^n)} = 3^1 = 3.$$

Cũng tương tự, ta tìm được $C = \sqrt[3]{45}$.

Tóm lại nhờ phép toán giới hạn chúng ta có thể định nghĩa được các biểu thức $F_\infty$ chứa một số vô hạn các phép tính. Khi đó ta hiểu $F_\infty$ như giới hạn khi $n \to \infty$ của biểu thức $F_n$, ở $F_n$ phép toán của chúng ta gặp $n$ lần. Hơn nữa từ đó ta có thể nói đến việc giải các «phương trình» không bình thường chứa các biểu thức $F_\infty$. Chẳng hạn các phương trình sau:

$$\sqrt{x + \sqrt{x + \sqrt{x + \dots}}} = 2$$

$$\sqrt{x\sqrt{x\sqrt{x\dots}}} = 3$$

$$(x + 1)^{(x + 1)^{(x + 1)^{\iddots}}} = 4.$$

Khi giải các phương trình này trước hết cần định nghĩa rõ ràng phép toán $F_\infty$ và chứng minh sự tồn tại của giới hạn.

Các biểu thức loại $F_\infty$ thường gặp khi tính gần đúng. Chẳng hạn để tính gần đúng căn bậc $3$ của một số $a$ ta lấy số gần đúng thứ nhất $a_0 = a > 0$, số gần đúng tiếp theo

$$a_1 = \frac{1}{3}\left(2a_0 + \frac{a}{a_0^2}\right)$$

và tổng quát

$$a_n = \frac{1}{3}\left(2a_{n-1} + \frac{a}{a_{n-1}^2}\right).$$

Dễ dàng chứng minh được rằng dãy $a_n$ có giới hạn hữu hạn. Gọi $\lim a_n = s$. Khi đó $s > 0$ và

$$s = \frac{1}{3}\left(2s + \frac{a}{s^2}\right)$$

hay $s^3 = a$. Suy ra $s = \sqrt[3]{a}$.

Trong thí dụ trên, dãy gần đúng $a_n$ được cho bởi hệ thức

$$a_n = f(a_{n-1})$$

trong đó $f(x) = \dfrac{1}{3}\left(2x + \dfrac{a}{x^2}\right)$ và giới hạn $s$ của dãy $a_n$ là nghiệm của phương trình

$$f(x) = x. \tag{5}$$

Giả sử ta cần giải phương trình $(5)$ trong đó $f$ là một hàm nào đấy có miền xác định $D$. Ta lấy một điểm $a_0 \in D$ và xác định dãy theo hệ thức truy hồi

$$a_n = f(a_{n-1}).$$

Giả thiết rằng $a_n \in D$ với mọi $n \in \mathbb{N}$.

**Định lý 1.** Nếu dãy $a_n$ hội tụ về $s$ và hàm $f$ liên tục khi $x = s$ thì $s$ là nghiệm của phương trình $(5)$.

Bây giờ ta hãy xét các biểu thức loại $F_\infty$:

$$\sqrt{2}^{\sqrt{2}^{\sqrt{2}^{\iddots}}} \qquad \text{và} \qquad \left(\frac{1}{2}\right)^{\left(\frac{1}{2}\right)^{\left(\frac{1}{2}\right)^{\iddots}}}.$$

Liên quan đến điều đó ta hãy xét tính hội tụ của dãy

$$\begin{cases}
x_0 = 1 \\
x_n = a^{x_{n-1}} & (n \ge 1).
\end{cases} \tag{6}$$

Dĩ nhiên tính hội tụ của dãy này phụ thuộc vào tham số $a$. Từ định lý 1 ta nhận thấy rằng nếu $\lim x_n = s$ thì $s$ là nghiệm của phương trình $a^x = x$.

Đối với dãy $(6)$ ta có:

**Định lý 2.** Dãy $(6)$ hội tụ khi và chỉ khi

$$(1/e)^e \le a \le e^{1/e}$$

với

$$(1/e)^e = 0{,}065988\dots, \qquad e^{1/e} = 1{,}444668\dots$$

Theo định lý 2 thì các biểu thức

$$\sqrt{2}^{\sqrt{2}^{\sqrt{2}^{\iddots}}} \qquad \text{và} \qquad \left(\frac{1}{2}\right)^{\left(\frac{1}{2}\right)^{\left(\frac{1}{2}\right)^{\iddots}}}$$

là có ý nghĩa. Còn các biểu thức sau là không có nghĩa:

$$\left(\frac{3}{2}\right)^{\left(\frac{3}{2}\right)^{\left(\frac{3}{2}\right)^{\iddots}}} \qquad \text{và} \qquad \left(\frac{1}{100}\right)^{\left(\frac{1}{100}\right)^{\left(\frac{1}{100}\right)^{\iddots}}}.$$
