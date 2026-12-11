---
layout: thtt_article
title: "Hãy bàn thêm về bất đẳng thức"
slug: "06-hay-ban-them-ve-bat-dang-thuc"
section: "Bạn đọc trao đổi ý kiến"
author: "Lê Thống Nhất"
issue: 112
month: "1–2"
year: 1980
magazine_pages: "14–16"
lang: vi
permalink: /thtt/112/06-hay-ban-them-ve-bat-dang-thuc/
---

Các bạn thân mến!

Ở bài này tôi muốn bàn với các bạn một vài vấn đề về bất đẳng thức. Vì đã có nhiều người bàn nên không hiểu những lời bàn này có thêm được gì mới hay không, nhưng dù sao tôi cũng vui lòng vì mình làm một việc tự rèn luyện bổ ích và trao đổi cùng các bạn.

## 1. Hãy nhìn ra bất đẳng thức từ đẳng thức

Đẳng thức diễn đạt quan hệ bằng nhau (đây là quan hệ tương đương — nói theo ngôn ngữ hiện đại), còn bất đẳng thức diễn đạt sự không bằng nhau, so sánh cái này với cái kia (đây là quan hệ thứ tự), vậy mà trong nhiều trường hợp các bất đẳng thức được sinh ra từ những đẳng thức.

**Ví dụ 1.** Từ đẳng thức:

$$\sin x + \cos x = \sqrt{2}\cos\left(x - \frac{\pi}{4}\right),$$

do $|\cos(x - \pi/4)| \le 1$ nên ta có được bất đẳng thức

$$|\sin x + \cos x| \le \sqrt{2}.$$

*(Các bạn hãy liên hệ với bài thi đại học năm 1970).*

**Ví dụ 2.** Từ đẳng thức:

$$\operatorname{tg} x + \operatorname{cotg} x = \frac{2}{\sin 2x},$$

do $|\sin 2x| \le 1$ nên ta có bất đẳng thức:

$$|\operatorname{tg} x + \operatorname{cotg} x| \ge 2.$$

*(Các bạn nhớ lại đề thi vào đại học năm 1974).*

**Ví dụ 3.** Từ đẳng thức:

$$\sin^4 x + \cos^4 x = 1 - \frac{\sin^2 2x}{2},$$

do $0 \le \sin^2 2x \le 1$ nên suy ra bất đẳng thức:

$$\frac{1}{2} \le \sin^4 x + \cos^4 x \le 1.$$

*(Các bạn liên hệ với đề thi vào đại học năm 1976).*

Mặt khác rất nhiều bài toán mang nội dung bất đẳng thức được phát biểu dưới hình thức đẳng thức. Đối với các bài toán này việc phát hiện đúng nội dung bất đẳng thức sẽ mang lại lời giải đẹp và thích hợp.

**Ví dụ 4.** Kỳ thi toán quốc tế lần thứ 21 có bài: «Tìm tất cả các giá trị thực của $a$ để tồn tại các số không âm $x_1, x_2, x_3, x_4, x_5$ thỏa mãn:

$$\sum_{k=1}^{5} k x_k = a, \qquad \sum_{k=1}^{5} k^3 x_k = a^2, \qquad \sum_{k=1}^{5} k^5 x_k = a^3.\text{»}$$

Đề toán chỉ xuất hiện các đẳng thức, nhưng nếu để ý áp dụng bất đẳng thức Bunhiacôpski ta sẽ nhìn ra:

$$\left(\sum_{k=1}^{5} k x_k\right)\left(\sum_{k=1}^{5} k^5 x_k\right) \ge \left(\sum_{k=1}^{5} k^3 x_k\right)^2.$$

Như vậy nếu có các đẳng thức ở đề toán xảy ra thì bất đẳng thức trên xảy ra dấu bằng (vì $a \cdot a^3 = (a^2)^2$). Mà điều kiện để xảy ra dấu bằng ở bất đẳng thức này thì ta đã rõ.

**Ví dụ 5.** Đề thi vào Đại học năm 1976 (khối B) có bài:

«Chứng minh rằng điều kiện cần và đủ để tam giác trở thành tam giác đều là:

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{9}{a + b + c},$$

với $a, b, c$ là các độ dài các cạnh của tam giác.»

Nếu để ý đến bất đẳng thức Bunhiacôpski (dùng bất đẳng thức Côsi cũng được) ta sẽ có:

$$\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)(a + b + c) \ge 9.$$

Điều kiện cần và đủ để xảy ra đẳng thức ở đây thì đã biết: $1/a : a = 1/b : b = 1/c : c$, hay $a^2 = b^2 = c^2$, tức $a = b = c$, tam giác là đều.

Như vậy ta có thể sáng tác ra một loạt các bài toán điều kiện cần và đủ từ bài toán bất đẳng thức:

**Ví dụ 6.** Từ bất đẳng thức $S \le \dfrac{p^2}{3\sqrt{3}}$ với $S, p$ lần lượt là diện tích và nửa chu vi tam giác ta có thể phát biểu một điều kiện cần và đủ để tam giác đều là $S = \dfrac{p^2}{3\sqrt{3}}$.

**Ví dụ 7.** Từ bất đẳng thức

$$\frac{a}{p - a} + \frac{b}{p - b} + \frac{c}{p - c} \ge 6$$

với $a, b, c, p$ lần lượt là độ dài các cạnh và nửa chu vi của tam giác ta có thể phát biểu một điều kiện cần và đủ để tam giác đều là:

$$\frac{a}{p - a} + \frac{b}{p - b} + \frac{c}{p - c} = 6.$$

Giá như trong khi làm toán hay cụ thể là trong các kỳ thi các bạn nhìn rõ được các việc làm chuyển qua, chuyển lại giữa đẳng thức và bất đẳng thức thì chất lượng công việc của các bạn sẽ khá hơn nhiều.

## 2. Cái gì liên quan giữa bất phương trình và bất đẳng thức?

Ở phổ thông nếu hỏi các bạn giải bất phương trình hay chứng minh bất đẳng thức việc nào sẽ «dễ chịu» hơn thì nhiều bạn đều trả lời: giải bất phương trình! (Mặc dù ngay giải bất phương trình các bạn đó có thể còn giải nhầm hoặc chưa thạo). Thành ra có một tâm lý ở các bạn là «sợ» bất đẳng thức! Thế thì giữa hai việc này có gì liên quan không? Tưởng rằng ai cũng biết là với những giá trị của ẩn nằm trong miền nghiệm của bất phương trình thì khi đó các bất phương trình trở thành các bất đẳng thức đúng đắn. Nhưng ít bạn để ý là một bài toán bất phương trình có thể sinh ra nhiều bài toán bất đẳng thức (thậm chí là hóc búa).

**Ví dụ 8.** Giải bất phương trình:

$$\frac{\log_{0{,}3}|x - 2|}{x^2 - 4x} < 0$$

các bạn tìm được nghiệm là: $x < 0$; $1 < x < 2$; $2 < x < 3$; $x > 4$.

Từ đó có thể phát biểu một bài toán bất đẳng thức:

«Chứng minh rằng nếu $\dfrac{\pi}{2} \le x \le \sqrt{3}$ thì

$$\frac{\log_{0{,}3}|x - 2|}{x^2 - 4x} < 0.\text{»}$$

Chẳng qua các giá trị $\pi/2 \le x \le \sqrt{3}$ lấy để cho $x$ nằm trong miền nghiệm của bất phương trình, thế là xong. Thế mà khi phát biểu kiểu này sẽ gây ra một đám hỏa mù xung quanh cái giả thiết $\pi/2 \le x \le \sqrt{3}$, nhất là nhiều bạn nhìn thấy $\pi/2$ thì đã nghĩ đến lượng giác rồi. Xoay quanh con số $\pi/2$ và $\sqrt{3}$ để tìm ra lời giải thì thật là bế tắc.

**Ví dụ 9.** Từ việc giải bất phương trình:

$$\sin^3 x \sin\left(\frac{\pi}{2} - 3x\right) + \cos^3 x \cos\left(\frac{\pi}{2} - 3x\right) > \frac{3\sqrt{3}}{8}$$

có nghiệm là: $\dfrac{\pi}{12} + \dfrac{k\pi}{2} < x < \dfrac{\pi}{6} + \dfrac{k\pi}{2}$, các bạn có bài bất đẳng thức: «Chứng minh rằng nếu $\dfrac{4}{15} \le x \le \dfrac{1}{2}$ thì:

$$\sin^3 x \sin\left(\frac{\pi}{2} - 3x\right) + \cos^3 x \cos\left(\frac{\pi}{2} - 3x\right) > \frac{3\sqrt{3}}{8}.\text{»}$$

Vậy thì vấn đề sẽ xuất hiện là: Để chứng minh một số bất đẳng thức nào đấy có thể làm bằng phương pháp chuyển về giải bất phương trình, sau đó so sánh các giá trị của các ẩn đã cho với miền nghiệm của bất phương trình giải được.

**Ví dụ 10.** Chứng minh rằng với $0 < x < \dfrac{\pi}{4}$ hoặc $-\dfrac{\pi}{4} < x < 0$ thì:

$$\frac{\sin 2x - \cos 2x + 1}{\sin 2x + \cos 2x - 1} > 0.$$

Các bạn có thể giải dễ dàng bất phương trình tìm nghiệm và chỉ cần chỉ ra $0 < x < \pi/4$ và $-\pi/4 < x < 0$ đều nằm trong miền nghiệm của bất phương trình. Còn các bạn dùng các phương pháp khác thử xem?

## 3. Khi nào thì nghĩ đến việc «lượng giác hóa» các bất đẳng thức?

Các bạn chắc đều đã biết phương pháp dùng phép «lượng giác hóa» để chứng minh một số bất đẳng thức đại số. Vậy phải bàn với nhau kinh nghiệm khi nào sẽ làm được như vậy? Nhiều bạn cho rằng cần phải có những giả thiết $x^2 + y^2 = 1$, $u^2 + v^2 = 1$ thì mới lượng giác hóa được, vì lúc bấy giờ đặt $x = \sin\alpha$, $y = \cos\alpha$, ... Chẳng hạn như:

**Ví dụ 11.** Chứng minh rằng nếu $x^2 + y^2 = 1$ thì $-\sqrt{2} \le x + y \le \sqrt{2}$. Các bạn đặt như sau: $x = \sin\alpha$, $y = \cos\alpha$ thì sẽ đưa về dạng lượng giác ở ví dụ 1.

**Ví dụ 12.** Chứng minh rằng nếu $x^2 + y^2 = 1$ và $u^2 + v^2 = 1$ thì $-\sqrt{2} \le x(u - v) + y(u + v) \le \sqrt{2}$. Các bạn đặt $x = \sin\alpha$, $y = \cos\alpha$, $u = \sin\beta$, $v = \cos\beta$ thì sẽ «lượng giác hóa» bất đẳng thức cần chứng minh. (Có thể đặt $x = \sin\alpha$, $y = \cos\alpha$, $(u - v)/\sqrt{2} = \sin\beta$, $(u + v)/\sqrt{2} = \cos\beta$).

Hay là khi gặp $xy = 1$ thì đặt $x = \operatorname{tg}\alpha$, $y = \operatorname{cotg}\alpha$. Chẳng hạn như:

**Ví dụ 13.** Chứng minh rằng với mọi $x \ne 0$ thì $|x + 1/x| \ge 2$. Các bạn chỉ cần đặt $x = \operatorname{tg}\alpha$, $1/x = \operatorname{cotg}\alpha$ sẽ đưa về dạng lượng giác ở ví dụ 2.

Nhưng thực ra không chỉ có thế, dưới đây ta chỉ ra những ví dụ như vậy.

**Ví dụ 14.** Chứng minh rằng:

$$\frac{a^4 + b^4}{2} \ge \left(\frac{a + b}{2}\right)^4.$$

Ở đây ta thấy chỉ cần xét trường hợp $a > 0, b > 0$. (Các bạn thử giải thích xem vì sao?). Như vậy ta có thể coi $a$ và $b$ là các độ dài của hai cạnh góc vuông của một tam giác vuông, lúc đó tam giác vuông hoàn toàn xác định có độ dài $c$ của cạnh huyền và góc $\alpha$ đối diện với cạnh độ dài $a$ thỏa mãn các đẳng thức:

$$a = c\sin\alpha, \qquad b = c\cos\alpha.$$

Do đó ta cần chứng minh:

$$\frac{c^4 \sin^4\alpha + c^4 \cos^4\alpha}{2} \ge \left(\frac{c\sin\alpha + c\cos\alpha}{2}\right)^4$$

hay:

$$\frac{\sin^4\alpha + \cos^4\alpha}{2} \ge \left(\frac{\sin\alpha + \cos\alpha}{2}\right)^4.$$

Nhưng theo ví dụ 3 thì $\sin^4\alpha + \cos^4\alpha \ge 1/2$, nên

$$\frac{\sin^4\alpha + \cos^4\alpha}{2} \ge \frac{1}{4}.$$

Theo ví dụ 1 thì $\sin\alpha + \cos\alpha \le \sqrt{2}$ nên

$$\left(\frac{\sin\alpha + \cos\alpha}{2}\right)^4 \le \left(\frac{\sqrt{2}}{2}\right)^4 = \frac{1}{4}.$$

Từ đó ta có bất đẳng thức cần chứng minh.

Như vậy tam giác vuông có thể dùng làm nhịp cầu để nối các bất đẳng thức đại số với các bất đẳng thức lượng giác (tất nhiên trong một phạm vi nào đó). Các bạn tự giải thử bài toán sau:

**Ví dụ 15.** Chứng minh rằng nếu $m > n > 0$ thì

$$\sqrt{m^2 - n^2} + \sqrt{2mn - n^2} \ge m.$$

Chú ý là do $m > n$ nên các bạn hãy đặt khác ví dụ 14 để $m$ và $n$ đừng bình đẳng!

Trong khuôn khổ một bài báo, tôi mới chỉ bàn đến ba vấn đề xung quanh bất đẳng thức. Rất mong các bạn hãy bàn thêm nữa để chúng ta sẽ gom góp lại để được nhiều điều bổ ích. Chúc các bạn thành công.
