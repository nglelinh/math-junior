---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 416)"
slug: "11-giai-bai-ky-truoc-416"
section: "Giải bài kì trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 420
month: "06"
year: 2012
magazine_pages: "18–26, tiếp tr. 27"
pages: "18–27"
lang: vi
permalink: /thtt/420/11-giai-bai-ky-truoc-416/
---

## Bài T1/416

**Đề bài.** *Tìm tất cả các số tự nhiên $x, y, z$ thỏa mãn $2010^x + 2011^y = 2012^z$.*

**Lời giải.** Với mỗi số tự nhiên $x, y$ thì $2010^x \ge 1$ và $2011^y \ge 1$ nên từ

$$2010^x + 2011^y = 2012^z \quad (1)$$

suy ra $2012^z \ge 2$, tức là $z \ge 1$ và $2012^z$ là số chẵn. Hơn nữa, $2011^y$ là số lẻ nên $2010^x$ là số lẻ, suy ra $x = 0$ và $2010^x = 1$. Ta đưa về xét các số tự nhiên $y, z$ thỏa mãn

$$1 + 2011^y = 2012^z. \quad (2)$$

- a) Với $z = 1$ thì $1 + 2011^y = 2012$, suy ra $y = 1$ thỏa mãn (2).
- b) Với $z \ge 2$ thì $2012^z = 4^z \cdot 503^z$ chia hết cho $8$. \quad (3)

Ta có $2011 = 8k + 3$ với $k = 251$.

- Khi $y = 2n$ thì $(8k + 3)^{2n} = (8h + 1)^n = 8t + 1$, với $n, h, t$ là các số nguyên dương.
- Khi $y = 2n + 1$ thì $(8k + 3)^{2n+1} = (8k + 3)^{2n}(8k + 3) = (8t + 1)(8k + 3) = 8s + 3$, với $s$ là số nguyên dương.

Từ trên suy ra tổng $1 + 2011^y = 1 + (8k + 3)^y$ không chia hết cho $8$. Từ đó và (3) suy ra không tồn tại các số nguyên dương $y$ và $z \ge 2$ thỏa mãn (3).

Vậy chỉ có một bộ số tự nhiên $x = 0, y = 1, z = 1$ thỏa mãn (1). $\blacksquare$

**Nhận xét.** Nhiều bạn chỉ ra được đáp số, nhưng chưa lập luận chặt chẽ rằng *chỉ có một* bộ số tự nhiên $x = 0, y = 1, z = 1$ thỏa mãn (2). Có 5 bạn (THCS Cao Xuân Huy, Diễn Châu, Nghệ An) có lời giải đúng.

*VIỆT HẢI*

---

## Bài T2/416

**Đề bài.** *Cho $100$ số tự nhiên $a_1, a_2, a_3, \dots, a_{100}$ thỏa mãn*

$$\frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3} + \dots + \frac{1}{a_{100}} = \frac{101}{2}.$$

*Chứng minh rằng ít nhất hai trong $100$ số tự nhiên trên bằng nhau.*

**Lời giải.** Giả sử không có hai số nào trong $100$ số tự nhiên $a_1, a_2, \dots, a_{100}$ là bằng nhau. Khi đó ta có

$$\frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3} + \dots + \frac{1}{a_{100}} \le 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{100}$$

$$< 1 + \underbrace{\frac{1}{2} + \frac{1}{2} + \dots + \frac{1}{2}}_{99 \text{ số hạng}} = 1 + \frac{99}{2} = \frac{101}{2}, \quad \text{trái giả thiết.}$$

Vậy ít nhất hai trong $100$ số tự nhiên đã cho phải bằng nhau. $\blacksquare$

**Nhận xét.**

1) Nhiều bạn tham gia giải và đều cho lời giải đúng.
2) Bằng cách chứng minh tương tự, ta có kết quả tổng quát sau: *Cho $n$ số tự nhiên $a_1, a_2, \dots, a_n$ ($n > 2$) thỏa mãn $\dfrac{1}{a_1} + \dfrac{1}{a_2} + \dots + \dfrac{1}{a_n} = \dfrac{n + 1}{2}$. Khi đó có ít nhất hai trong số $n$ số tự nhiên trên bằng nhau.*
3) Đông đảo các bạn học sinh THCS từ Vĩnh Phúc, Hà Nội, Bắc Ninh, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Quảng Trị, Trà Vinh có lời giải tốt.

*NGUYỄN XUÂN BÌNH*

---

## Bài T3/416

**Đề bài.** *Cho các số thực dương $a, b, c$. Chứng minh rằng*

$$\frac{(a + b)^2}{ab} + \frac{(b + c)^2}{bc} + \frac{(c + a)^2}{ca} \ge 9 + 2\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right). \quad (1)$$

**Lời giải.** *(Theo bạn Chu Văn Trang, 9A, THCS Yên Phong, Bắc Ninh).*

Ta có

$$A = \frac{(a + b)^2}{ab} + \frac{(b + c)^2}{bc} + \frac{(c + a)^2}{ca} = \frac{a}{b} + \frac{b}{a} + \frac{b}{c} + \frac{c}{b} + \frac{c}{a} + \frac{a}{c} + 6.$$

Áp dụng bất đẳng thức Cauchy cho hai số dương, ta có

$$\frac{a}{b} + \frac{b}{a} \ge 2\sqrt{\frac{a}{b}\cdot\frac{b}{a}} = 2; \quad \frac{b}{c} + \frac{c}{b} \ge 2; \quad \frac{c}{a} + \frac{a}{c} \ge 2.$$

Từ đó suy ra $A \ge 12. \quad (2)$

Áp dụng bất đẳng thức $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y} \quad (*)$ với $x > 0, y > 0$, ta cũng có

$$\frac{a}{b} + \frac{a}{c} = a\left(\frac{1}{b} + \frac{1}{c}\right) \ge \frac{4a}{b + c}; \quad \frac{b}{a} + \frac{b}{c} \ge \frac{4b}{a + c}; \quad \frac{c}{a} + \frac{c}{b} \ge \frac{4c}{a + b}.$$

Suy ra

$$A \ge 4\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right) + 6. \quad (3)$$

Từ (2) và (3), ta có

$$2A \ge 18 + 4\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right)$$

hay

$$A \ge 9 + 2\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right).$$

Vậy bất đẳng thức (1) được chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c. \quad \blacksquare$

**Nhận xét.** Các bạn tham gia đều giải được bài toán này với nhiều cách giải khác nhau. Nhưng chủ yếu cách giải của các bạn sử dụng bất đẳng thức $(*)$ và bất đẳng thức Nesbit: *Với $a > 0, b > 0, c > 0$ thì $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2}$.* Ngoài bạn *Trang*, nhiều bạn từ Bắc Ninh, Phú Thọ, Vĩnh Phúc, Nam Định, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định, Hà Nội có lời giải tốt.

*TRẦN HỮU NAM*

---

## Bài T4/416

**Đề bài.** *Giải phương trình*

$$4x^2 + 14x + 11 = 4\sqrt{6x + 10}. \quad (1)$$

**Lời giải.** Điều kiện $x \ge -\dfrac{5}{3}$.

$$(1) \Leftrightarrow 4x^2 + 20x + 25 = 6x + 10 + 4\sqrt{6x + 10} + 4$$

$$\Leftrightarrow (2x + 5)^2 = \left(\sqrt{6x + 10} + 2\right)^2$$

$$\Leftrightarrow |2x + 5| = \sqrt{6x + 10} + 2. \quad (2)$$

Do $x \ge -\dfrac{5}{3}$ nên $2x + 5 \ge 2\cdot\left(-\dfrac{5}{3}\right) + 5 > 0$, suy ra

$$(2) \Leftrightarrow 2x + 5 = \sqrt{6x + 10} + 2 \Leftrightarrow 2x + 3 = \sqrt{6x + 10}$$

$$\Leftrightarrow \begin{cases} 2x + 3 \ge 0 \\ (2x + 3)^2 = 6x + 10 \end{cases} \Leftrightarrow \begin{cases} x \ge -\dfrac{3}{2} \\ 4x^2 + 6x - 1 = 0 \end{cases} \Leftrightarrow x = \frac{-3 + \sqrt{13}}{4} \quad (\text{thỏa mãn ĐK}).$$

Vậy PT (1) có nghiệm duy nhất $x = \dfrac{-3 + \sqrt{13}}{4}. \quad \blacksquare$

**Nhận xét.**

1) Rất nhiều bạn tham gia giải bài này và đưa ra nhiều cách khác nhau. Chẳng hạn, bình phương hai vế và đưa về phương trình tích $(4x^2 + 6x - 1)(4x^2 + 22x + 39) = 0$. Hoặc đặt $t = \sqrt{6x + 10}$ ($t \ge 0$), rồi chuyển về phương trình $(t^2 + 3t + 11)(t^2 - 3t - 1) = 0$ cũng cho kết quả đúng, tuy nhiên lời giải dài dòng hơn.
2) Một số bạn không chú ý đến điều kiện của ẩn dẫn đến kết luận PT (1) có hai nghiệm $x_{1,2} = \dfrac{-3 \pm \sqrt{13}}{4}$ (!!).
3) Tuyên dương nhiều bạn có lời giải tốt từ Phú Thọ, Vĩnh Phúc, Hà Nội, Bắc Ninh, Nam Định, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định, Tiền Giang.

*PHẠM THỊ BẠCH NGỌC*

---

## Bài T5/416

**Đề bài.** *Cho tam giác $ABC$. Gọi $D, E$ theo thứ tự là tiếp điểm đường tròn $(I)$ nội tiếp tam giác với các cạnh $BC, CA$. Gọi $K$ là điểm đối xứng của $D$ qua trung điểm cạnh $BC$, đường thẳng qua $K$ vuông góc với $BC$ cắt $DE$ tại $L$. Gọi $N$ là trung điểm của $KL$, chứng minh rằng $BN$ vuông góc với $AK$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/11-bai-t5-416.svg' | relative_url }}" alt="Hình vẽ giải bài T5/416">
  <figcaption>Hình bài T5/416</figcaption>
</figure>

Trước hết ta chứng minh rằng, nếu $H$ là điểm đối xứng của $D$ qua $I$ thì ba điểm $A, H, K$ thẳng hàng.

Thật vậy, gọi $PQ$ là tiếp tuyến của đường tròn $(I)$ tại tiếp điểm $H$ ($P \in AB; Q \in AC$) và $K'$ là giao điểm của $AH$ với $BC$. Khi đó ta dễ thấy

$$\triangle PHI \backsim \triangle IDB \Rightarrow \frac{PH}{ID} = \frac{IH}{DB} \Rightarrow PH \cdot DB = r^2$$

($r$ là bán kính của đường tròn $(I)$).

Tương tự $HQ \cdot DC = r^2$, suy ra $PH \cdot DB = HQ \cdot DC$. Suy ra

$$\frac{PH}{DC} = \frac{HQ}{DB} = \frac{PH + HQ}{DB + DC} = \frac{PQ}{BC} = \frac{AP}{AB} = \frac{PH}{BK'}.$$

Do đó $BK' = DC$, mà $BK = DC$ nên $K \equiv K'$. Vậy ba điểm $A, H, K$ thẳng hàng. \quad (1)

Vì $DE \perp IC$ nên $\widehat{DLK} = \widehat{ICD} \Rightarrow \tan\widehat{DLK} = \tan\widehat{ICD}$

$$\Rightarrow \frac{DK}{LK} = \frac{ID}{CD} \Rightarrow \frac{DK}{2KN} = \frac{HD}{2CD} \Rightarrow \frac{DK}{KN} = \frac{HD}{BK}$$

$$\Rightarrow \triangle DKH \backsim \triangle KNB \text{ (c.g.c)} \Rightarrow \widehat{DHK} = \widehat{KBN} \Rightarrow HK \perp BN. \quad (2)$$

Từ (1) và (2) suy ra $AK \perp BN. \quad \blacksquare$

**Nhận xét.**

1) Chỉ có bốn bạn giải bài này và đều cho lời giải đúng. Các bạn đều chứng minh theo hai ý (1) và (2). Để chứng minh (2), bạn *Trang* (Bắc Ninh) đưa ra một cách khác cũng thú vị là: Lấy $G$ là điểm đối xứng với $N$ qua trung điểm $M$ của $BC$, để chứng minh $HK \perp BN$, bạn chứng minh $IM \perp GC$.
2) Bốn bạn cho lời giải đúng: Chu Văn Trang (Bắc Ninh), Phạm Lê Vương Đoàn (TP. Hồ Chí Minh), Lê Trần Kiên (Nghệ An), và một bạn quên ghi địa chỉ ở bài làm.

*PHAN THỊ MINH NGUYỆT*

---

## Bài T6/416

**Đề bài.** *Tìm giá trị lớn nhất của biểu thức*

$$A = \frac{mn}{(m + 1)(n + 1)(m + n + 1)}$$

*trong đó $m, n$ là các số tự nhiên.*

**Lời giải.** Không giảm tính tổng quát giả sử $m \le n$.

- Nếu $m = 0$ thì $A = 0$. \quad (1)
- Nếu $m = 1$ thì $A = \dfrac{n}{2(n + 1)(n + 2)}$. Sử dụng BĐT Cauchy cho hai số dương ta thấy

$$(n + 1)(n + 2) > 4n\sqrt{2} \Rightarrow A < \frac{1}{8\sqrt{2}}. \quad (2)$$

- Nếu $2 \le m \le n$ thì ta có

$$\frac{1}{A} = m + n + 3 + \frac{2}{m} + \frac{2}{n} + \frac{1}{mn} + \frac{m}{n} + \frac{n}{m}.$$

Sử dụng BĐT Cauchy cho các số dương ta có

$$\frac{m}{n} + \frac{n}{m} \ge 2 \quad (3)$$

$$\frac{1}{mn} + \frac{m}{8} + \frac{n}{8} \ge 3\sqrt[3]{\frac{1}{64}} = \frac{3}{4} \quad (4)$$

$$\frac{m}{2} + \frac{n}{2} + \frac{2}{m} + \frac{2}{n} \ge 4. \quad (5)$$

Các đẳng thức xảy ra khi $m = n = 2$. Lại có $m \ge 2, n \ge 2$ nên

$$\frac{3m}{8} + \frac{3n}{8} \ge \frac{3}{2}. \quad (6)$$

Cộng (3), (4), (5), (6) theo vế ta có

$$m + n + \frac{2}{m} + \frac{2}{n} + \frac{1}{mn} + \frac{m}{n} + \frac{n}{m} \ge \frac{33}{4}.$$

Suy ra $\dfrac{1}{A} \ge \dfrac{33}{4} + 3 = \dfrac{45}{4}$. Vậy $A \le \dfrac{4}{45}$. \quad (7)

Đẳng thức xảy ra khi và chỉ khi $m = n = 2$.

Từ (1), (2) và (7) suy ra GTLN của $A$ là $\dfrac{4}{45}$ đạt được khi và chỉ khi $m = n = 2. \quad \blacksquare$

**Nhận xét.** Có ít bạn tham gia giải bài toán trên và đa số đều cho lời giải đúng (các bạn đến từ Vĩnh Phúc, Hưng Yên, Hà Nội, Nam Định, Nghệ An, Bến Tre).

*NGUYỄN THANH HỒNG*

---

## Bài T7/416

**Đề bài.** *Cho tam giác $ABC$ ($AB > AC$) nội tiếp đường tròn $(O)$. Đường phân giác ngoài góc $BAC$ cắt lại đường tròn $(O)$ tại điểm $E$; $M, N$ lần lượt là trung điểm các cạnh $BC, CA$; $F$ là hình chiếu của $E$ trên $AB$, $K$ là giao điểm của $MN$ và $AE$. Chứng minh rằng $KF$ song song với $BC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/11-bai-t7-416.svg' | relative_url }}" alt="Hình vẽ giải bài T7/416">
  <figcaption>Hình bài T7/416</figcaption>
</figure>

Gọi $D$ là điểm chính giữa của cung $BC$ không chứa điểm $A$, ta thấy $AD \perp AE$. \quad (1)

Mặt khác, dễ thấy $ED$ là đường kính của đường tròn $(O)$ vuông góc với dây cung $BC$ tại điểm $M$. Từ đó bốn điểm $B, E, F, M$ cùng nằm trên một đường tròn, suy ra $\widehat{FME} = \widehat{FBE} = \widehat{ABE} = \widehat{ADE}$, dẫn đến $MF \parallel AD$. \quad (2)

Từ (1) và (2) suy ra $MF \perp AE$. \quad (3)

Lại vì $MN \parallel AB$; $EF \perp AB$ nên $EF \perp MN$. \quad (4)

Từ (3) và (4) ta thấy $F$ là trực tâm tam giác $MEK$. Từ đó $KF \perp EM$, mà $EM \perp BC$ suy ra $KF \parallel BC$ (đpcm). $\blacksquare$

**Nhận xét.** Số bài gửi về Tòa soạn rất nhiều, tất cả đều giải đúng. Nhiều bạn học sinh bậc THCS từ Phú Thọ, Bắc Ninh, Thanh Hóa, Nghệ An, Quảng Ngãi, Bình Định có lời giải gọn hơn cả.

*HỒ QUANG VINH*

---

## Bài T8/416

**Đề bài.** *Giải phương trình*

$$\sin^{2n+1} x + \sin^n 2x + (\sin^n x - \cos^n x)^2 - 2 = 0$$

*với $n$ là số nguyên dương cho trước.*

**Lời giải.** Phương trình đã cho tương đương với

$$\sin^{2n+1} x + \left(1 - \frac{1}{2^{n-1}}\right)\sin^n 2x + \sin^{2n} x + \cos^{2n} x = 2. \quad (1)$$

Ta chứng minh rằng $\text{VT}(1) \le 2. \quad (2)$

Thật vậy, dễ thấy rằng $\cos^{2n} x \le 2\cos^{2n} x$ và $\sin^{2n+1} x \le \sin^{2n} x$ (vì $|\sin x| \le 1$), nên

$$\text{VT}(1) \le \left(1 - \frac{1}{2^{n-1}}\right)\sin^n 2x + 2(\sin^{2n} x + \cos^{2n} x). \quad (3)$$

- Với $n = 1$, từ (3) ta có ngay $\text{VT}(1) \le 2$. Đẳng thức xảy ra khi và chỉ khi
  $$\begin{cases} \sin^3 x = \sin^2 x \\ \cos^2 x = 0 \end{cases} \Leftrightarrow \sin x = 1.$$
- Với $n \ge 2$, ta có $0 < 1 - \dfrac{1}{2^{n-1}} < 1$ và $\sin^{2n} x + \cos^{2n} x \le \sin^4 x + \cos^4 x$; $\sin^n 2x \le \sin^2 2x = 4\sin^2 x \cos^2 x$ (vì $|\cos x| \le 1$; $|\sin 2x| \le 1$) nên từ (3) suy ra
  $$\text{VT}(1) \le 4\sin^2 x \cos^2 x + 2(\sin^4 x + \cos^4 x) = 2(\sin^2 x + \cos^2 x)^2 = 2.$$
  Đẳng thức xảy ra khi và chỉ khi
  $$\begin{cases} \sin^{2n+1} x = \sin^{2n} x = \sin^4 x \\ \cos^{2n} x = \cos^4 x = 0 \end{cases} \Leftrightarrow \sin x = 1.$$

Như vậy bất đẳng thức (2) thỏa mãn với mọi số nguyên dương $n$.

Phương trình (1) được thỏa mãn khi và chỉ khi dấu đẳng thức của (2) xảy ra. Điều đó tương đương với

$$\sin x = 1 \Leftrightarrow x = \frac{\pi}{2} + 2k\pi \quad (k \in \mathbb{Z}).$$

Vậy phương trình đã cho có nghiệm là $x = \dfrac{\pi}{2} + 2k\pi \; (k \in \mathbb{Z}). \quad \blacksquare$

**Nhận xét.** Có ít bạn tham gia gửi bài giải. Một số bạn sử dụng bất đẳng thức Cauchy tổng quát và công thức khai triển nhị thức Newton để chứng minh (2), làm như vậy dài và phức tạp. Có 3 bạn có lời giải tốt đến từ Nghệ An, Đồng Nai và Bến Tre.

*NGUYỄN ANH DŨNG*

---

## Bài T9/416

**Đề bài.** *Tìm tất cả các đa thức $P(x)$ sao cho*

$$\begin{cases} P(2) = 12 \\ P(x^2) = x^2(x^2 + 1)P(x), \; \forall x \in \mathbb{R}. \end{cases}$$

**Lời giải.** Giả sử $P(x)$ là đa thức thỏa mãn điều kiện bài toán. Kí hiệu $n$ là bậc của đa thức. So sánh bậc của hai vế ta có $2n = 4 + n \Rightarrow n = 4$.

Từ giả thiết ta suy ra $P(x) \;\vdots\; x(x + 1)$ và nếu cho $x = 0$ ta nhận được $P(0) = 0$. Do đó $P(x^2) = x^2(x^2 + 1)P(x) \;\vdots\; x^3$.

Từ các nhận xét trên ta suy ra

$$P(x) = x(x + 1)(ax^2 + bx).$$

Như vậy $P(x^2) = x^2(x^2 + 1)(ax^4 + bx^2)$. Do đó

$$x^2(x^2 + 1)(ax^4 + bx^2) = x^2(x^2 + 1) \cdot x(x + 1)(ax^2 + bx).$$

Chia cả hai vế cho $x^4(x^2 + 1)$ ta có

$$ax^2 + b = (x + 1)(ax + b) \Leftrightarrow ax^2 + b = ax^2 + (a + b)x + b \Leftrightarrow a + b = 0 \Leftrightarrow b = -a.$$

Suy ra $P(x) = x(x + 1)(ax^2 - ax) = ax^2(x^2 - 1)$.

Chú ý $P(2) = 12 \Rightarrow 12 = a \cdot 2^2(2^2 - 1) \Rightarrow a = 1 \Rightarrow P(x) = x^2(x^2 - 1) = x^4 - x^2$.

Vậy $P(x) = x^4 - x^2$ là đa thức duy nhất thỏa mãn các điều kiện bài toán. $\blacksquare$

**Nhận xét.** Đây là bài toán đa thức dạng đơn giản. Một số bạn giải theo cách đơn giản hơn: $n = 4 \Rightarrow P(x) = ax^4 + bx^3 + cx^2 + dx + e$. Thay vào và đồng nhất hệ số, kết hợp với $P(2) = 12$ ta tính được $a = 1, c = -1, b = d = e = 0$. Cách giải này không phải dùng các lí luận của đa thức nhưng phải tính toán nhiều hơn. Nhiều bạn từ Vĩnh Phúc, Hưng Yên, Hà Nội, Nam Định, Thái Bình, Nghệ An, TP. Hồ Chí Minh, Đồng Nai, Đồng Tháp có lời giải tốt.

*NGUYỄN MINH ĐỨC*

---

## Bài T10/416

**Đề bài.** *Cho $n$ số hữu tỉ $r_1, r_2, \dots, r_n$ thỏa mãn $0 < r_i \le \dfrac{1}{2}$, $\displaystyle\sum_{i=1}^{n} r_i = 1$ ($n > 1$), và hàm số $f(x) = [x] + \left[x + \dfrac{1}{2}\right]$. Hãy tìm giá trị lớn nhất của biểu thức $P(k) = 2k - \displaystyle\sum_{i=1}^{n} f(k r_i)$ khi $k$ chạy trên tập hợp các số nguyên $\mathbb{Z}$ (kí hiệu $[x]$ chỉ phần nguyên của số thực $x$).*

**Lời giải.** Trước hết ta chứng minh

$$[x] + \left[x + \frac{1}{2}\right] = [2x]. \quad (1)$$

Thật vậy, đặt $a = x - [x]$, $0 \le a < 1$. Khi đó

$$[x] + \left[x + \frac{1}{2}\right] = [x] + \left[a + [x] + \frac{1}{2}\right] = 2[x] + \left[a + \frac{1}{2}\right] \quad (2)$$

$$[2x] = \big[2[x] + 2a\big] = 2[x] + [2a]. \quad (3)$$

- Nếu $0 \le a < \dfrac{1}{2}$ thì $\left[a + \dfrac{1}{2}\right] = [2a] = 0$.
- Nếu $\dfrac{1}{2} \le a < 1$ thì $\left[a + \dfrac{1}{2}\right] = [2a] = 1$.

Từ (2) và (3) ta suy ra (1). Thành thử $f(x) = [2x] > 2x - 1$. Vậy

$$P(k) = 2k - \sum_{i=1}^{n} f(k r_i) < 2k - \sum_{i=1}^{n} (2k r_i - 1) = 2k - 2k\sum_{i=1}^{n} r_i + n = n.$$

Do $P(k)$ là số nguyên nên suy ra $P(k) \le n - 1$, $\forall k \in \mathbb{Z}$.

Bây giờ ta sẽ tìm $k$ để $P(k) = n - 1$. Giả sử $r_i = \dfrac{a_i}{b_i}$ với $a_i, b_i \in \mathbb{N}^*$; $0 < a_i \le \dfrac{b_i}{2}$, $i = 1, 2, \dots, n$.

Lấy $k = b_1 b_2 \dots b_n - 1 \in \mathbb{Z}$. Khi đó

$$k r_i = (b_1 b_2 \dots b_n - 1)r_i = (b_1 b_2 \dots b_n - b_i)r_i + b_i r_i - r_i = h_i + a_i - r_i$$

trong đó $h_i = (b_1 b_2 \dots b_n - b_i)r_i \in \mathbb{Z}$, vì $b_i r_i = a_i \in \mathbb{Z}$. Thành thử

$$2k r_i - f(k r_i) = 2(h_i + a_i - r_i) - [2h_i + 2a_i - 2r_i] = 1 - r_i.$$

Suy ra

$$P(k) = 2k\sum_{i=1}^{n} r_i - \sum_{i=1}^{n} f(k r_i) = \sum_{i=1}^{n} \big[2k r_i - f(k r_i)\big] = \sum_{i=1}^{n} (1 - r_i) = n - 1.$$

Vậy giá trị lớn nhất của $P(k)$ là $n - 1. \quad \blacksquare$

**Nhận xét.** Bài toán này có rất ít bạn tham gia giải và đều chưa có lời giải đúng. Có hai bạn đã chứng minh được $P(k) \le n - 1$ tuy nhiên khi chọn giá trị $k$ để đạt dấu bằng đã hiểu sai đầu bài là các số $r_1, \dots, r_n$ có thể thay đổi. Đầu bài là "cho trước $n$ số hữu tỉ $r_1, \dots, r_n$".

*ĐẶNG HÙNG THẮNG*

---

## Bài T11/416

**Đề bài.** *Giả sử hàm số $f: \mathbb{R} \to \mathbb{R}$ liên tục và thỏa mãn điều kiện $f(x) + f(x + 1006)$ là số hữu tỉ khi và chỉ khi $x \in \mathbb{R}$, $f(x + 20) + f(x + 12) + f(x + 2012)$ là số vô tỉ. Chứng minh rằng $f(x) = f(x + 2012)$ với mọi $x \in \mathbb{R}$.*

**Lời giải.** *(Theo bạn Lê Nhật Thăng, 11T, THPT chuyên Lương Văn Chánh, Phú Yên).*

Nhận xét rằng nếu một hàm số $g: \mathbb{R} \to \mathbb{R}$ liên tục và chỉ nhận các giá trị vô tỉ thì $g \equiv c$ với $c$ là một số vô tỉ nào đó.

Thật vậy, nếu không như vậy thì tồn tại cặp số thực phân biệt $x_1, x_2$ ($x_1 < x_2$) sao cho $g(x_1) \ne g(x_2)$. Do tính chất liên tục của hàm $g$ nên với số hữu tỉ $q \in (\min\{g(x_1), g(x_2)\}, \max\{g(x_1), g(x_2)\})$ cho trước, đều tồn tại $x_3 \in (x_1, x_2)$ để $g(x_3) = q$, điều này là không thể vì $g$ chỉ nhận giá trị vô tỉ.

Theo bài ra hàm số $f: \mathbb{R} \to \mathbb{R}$ liên tục và thỏa mãn điều kiện $f(x) + f(x + 1006)$ là số hữu tỉ khi và chỉ khi $x \in \mathbb{R}$, $f(x + 20) + f(x + 12) + f(x + 2012)$ là số vô tỉ. Điều này tương đương với hàm số $f: \mathbb{R} \to \mathbb{R}$ liên tục và thỏa mãn điều kiện $f(x) + f(x + 1006)$ là số vô tỉ khi và chỉ khi với $x \in \mathbb{R}$, số $f(x + 20) + f(x + 12) + f(x + 2012)$ là số hữu tỉ.

Do vậy, cặp hàm

$$\begin{cases} h_1(x) = f(x) + f(x + 1006) + f(x + 20) + f(x + 12) + f(x + 2012) \\ h_2(x) = f(x) + f(x + 1006) - f(x + 20) - f(x + 12) - f(x + 2012) \end{cases}$$

là các hàm liên tục và luôn nhận giá trị vô tỉ với mọi $x \in \mathbb{R}$.

Vậy theo nhận xét ở trên thì $h_1 \equiv c_1$, $h_2 \equiv c_2$ (với $c_1, c_2$ là các hằng số vô tỉ nào đó).

Suy ra

$$f(x) + f(x + 1006) = \frac{c_1 + c_2}{2}, \quad \forall x \in \mathbb{R} \quad (1)$$

và vì vậy

$$f(x + 1006) + f(x + 2012) = \frac{c_1 + c_2}{2}, \quad \forall x \in \mathbb{R}. \quad (2)$$

Từ (1) và (2) cho ta $f(x) = f(x + 2012)$ với mọi $x \in \mathbb{R}$ (đpcm). $\blacksquare$

**Nhận xét.** Có ít bạn tham gia gửi bài giải và chỉ có bạn *Lê Nhật Thăng* giải đúng bài toán này.

*NGUYỄN VĂN MẬU*

---

## Bài T12/416

**Đề bài.** *Cho tam giác $ABC$. Chứng minh rằng $\dfrac{m_a}{h_a} + \dfrac{m_b}{h_b} + \dfrac{m_c}{h_c} \le 1 + \dfrac{R}{r}$, trong đó $m_a, m_b, m_c$ theo thứ tự là độ dài các đường trung tuyến; $h_a, h_b, h_c$ theo thứ tự là độ dài các đường cao xuất phát từ $A, B, C$ và $R, r$ theo thứ tự là bán kính đường tròn ngoại tiếp, nội tiếp của tam giác.*

**Lời giải.** Trong lời giải này, kí hiệu $a, b, c$ theo thứ tự là độ dài các cạnh $BC, CA, AB$ của tam giác $ABC$, $A, B, C$ theo thứ tự chỉ số đo của các góc $\widehat{BAC}, \widehat{CBA}, \widehat{ACB}$ của tam giác $ABC$, $S_{XYZ}$ chỉ diện tích tam giác $XYZ$.

Có hai trường hợp xảy ra.

- **Trường hợp 1.** Tam giác $ABC$ nhọn.

Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$ và $M, N, P$ theo thứ tự là hình chiếu vuông góc của $O$ trên $BC, CA, AB$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/11-bai-t12-416-h1.svg' | relative_url }}" alt="Hình 1 bài T12/416 — Tam giác ABC nhọn">
  <figcaption>Hình 1</figcaption>
</figure>

Chú ý rằng

$$\begin{cases} MA \le MO + OA \\ NB \le NO + OB \\ PC \le PO + OC \end{cases}$$

và $2S_{ABC} = a \cdot h_a = b \cdot h_b = c \cdot h_c = (a + b + c)r$, ta có

$$\frac{m_a}{h_a} + \frac{m_b}{h_b} + \frac{m_c}{h_c} = \frac{m_a \cdot a}{h_a \cdot a} + \frac{m_b \cdot b}{h_b \cdot b} + \frac{m_c \cdot c}{h_c \cdot c}$$

$$\le \frac{(MO + OA)a}{2S_{ABC}} + \frac{(NO + OB)b}{2S_{ABC}} + \frac{(PO + OC)c}{2S_{ABC}}$$

$$= \frac{OM \cdot a}{2S_{ABC}} + \frac{ON \cdot b}{2S_{ABC}} + \frac{OP \cdot c}{2S_{ABC}} + \frac{R(a + b + c)}{2S_{ABC}}$$

$$= \frac{2S_{BOC} + 2S_{AOC} + 2S_{AOB}}{2S_{ABC}} + \frac{R(a + b + c)}{r(a + b + c)} = 1 + \frac{R}{r}.$$

Đẳng thức xảy ra khi tam giác $ABC$ đều.

- **Trường hợp 2.** Tam giác $ABC$ không nhọn.

Không mất tính tổng quát giả sử $\widehat{BAC} \ge 90^\circ$. Gọi $M, N, P$ theo thứ tự là trung điểm của $BC, CA, AB$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/11-bai-t12-416-h2.svg' | relative_url }}" alt="Hình 2 bài T12/416 — Tam giác ABC không nhọn">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $\widehat{BAC} \ge 90^\circ$ nên $AM \le \dfrac{1}{2}BC$. Do đó

$$\frac{m_a}{h_a} \le \frac{a^2}{2h_a \cdot a} = \frac{a^2}{4S_{ABC}}. \quad (1)$$

Mặt khác

$$\begin{cases} BN < BM + MN = \dfrac{1}{2}(BC + BA) \\ CP < CM + MP = \dfrac{1}{2}(CB + CA). \end{cases}$$

Do đó

$$\begin{cases} \dfrac{m_b}{h_b} < \dfrac{(a + c)b}{2h_b \cdot b} = \dfrac{(a + c)b}{4S_{ABC}} \\ \dfrac{m_c}{h_c} < \dfrac{(a + b)c}{2h_c \cdot c} = \dfrac{(a + b)c}{4S_{ABC}}. \end{cases} \quad (2)$$

Từ (1) và (2), chú ý rằng $a = 2R\sin A$ và $bc\sin A = 2S_{ABC} = (a + b + c)r$, suy ra

$$\frac{m_a}{h_a} + \frac{m_b}{h_b} + \frac{m_c}{h_c} < \frac{2bc}{4S_{ABC}} + \frac{a(a + b + c)}{4S_{ABC}} = \frac{2bc}{2bc\sin A} + \frac{2R\sin A(a + b + c)}{2r(a + b + c)}$$

$$= \frac{1}{\sin A} + \frac{R}{r}\sin A = \left(\frac{1}{\sin A} - 1\right) - \left(\frac{R}{r} - \frac{R}{r}\sin A\right) + 1 + \frac{R}{r}$$

$$= \frac{1 - \sin A}{\sin A} - (1 - \sin A)\frac{R}{r} + 1 + \frac{R}{r} = (1 - \sin A)\left(\frac{1}{\sin A} - \frac{R}{r}\right) + 1 + \frac{R}{r}. \quad (3)$$

Lại có:

- $1 - \sin A \ge 0 \quad (4)$
- $r < h_a \le m_a \le \dfrac{a}{2} = R\sin A$ (những kết quả quen thuộc). Do đó $\dfrac{1}{\sin A} - \dfrac{R}{r} < 0. \quad (5)$

Từ (3), (4) và (5) suy ra

$$\frac{m_a}{h_a} + \frac{m_b}{h_b} + \frac{m_c}{h_c} < 1 + \frac{R}{r}.$$

Tóm lại, trong cả hai trường hợp ta đều có

$$\frac{m_a}{h_a} + \frac{m_b}{h_b} + \frac{m_c}{h_c} \le 1 + \frac{R}{r}.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\blacksquare$

**Nhận xét.** Đây là bài toán khó, đặc biệt là trường hợp tam giác $ABC$ không nhọn. Rất nhiều bạn tham gia giải nhưng chỉ có hai bạn giải đúng (chú ý đến trường hợp tam giác $ABC$ không nhọn): Nguyễn Văn Minh (Đồng Nai) và Phạm Ngọc Lâm (Hà Nội).

*NGUYỄN MINH HÀ*

---

## Bài L1/416

**Đề bài.** *Hai lò xo nhẹ $L_1$ và $L_2$ có độ cứng lần lượt là $k_1 = 100\text{ N/m}$, $k_2 = 400\text{ N/m}$. Hai vật nhỏ $(1)$ và $(2)$ có thể trượt không ma sát trên mặt bàn nằm ngang và có khối lượng lần lượt là $m_1 = 100\text{ g}$, $m_2 = 400\text{ g}$. Người ta bố trí hệ như hình vẽ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/11-bai-l1-416.svg' | relative_url }}" alt="Hình vẽ bài L1/416 — Hai lò xo và hai vật nhỏ">
  <figcaption>Hình bài L1/416</figcaption>
</figure>

*Hai đầu mỗi lò xo gắn cố định vào tường tại điểm $M$ và điểm $N$, hai đầu còn lại gắn vào hai vật sao cho trục hai lò xo trùng nhau và luôn luôn nằm trên đường thẳng nằm ngang $MN$. Ở vị trí cân bằng, hai vật cách nhau một đoạn $a = 2\text{ cm}$. Lúc đầu vật $(2)$ đứng yên, còn vật $(1)$ được đưa đến vị trí để lò xo $L_1$ bị nén một đoạn $\Delta l_1 = 2\sqrt{5}\text{ cm}$ rồi thả nhẹ. Biết rằng vật $(1)$ sau va chạm lần đầu tiên với vật $(2)$ thì lò xo $L_1$ bị nén cực đại một đoạn $\Delta l_2 = 2\sqrt{2}\text{ cm}$. Tính khoảng thời gian từ lần va chạm đầu tiên đến lần va chạm thứ hai của hai vật.*

**Lời giải.** Do $\dfrac{k_1}{m_1} = \dfrac{k_2}{m_2} = 1000$ nên trước và sau va chạm cả hai vật dao động cùng tần số góc $\omega = 10\sqrt{10}\text{ rad/s}$. Gọi vận tốc của vật $(1)$ ngay trước và sau va chạm đầu tiên là $v_0$ và $v_1$, vận tốc của vật $(2)$ ngay sau va chạm là $v_2$. Ta có

$$v_0 = \omega\sqrt{\Delta l_1^2 - a^2} = 40\sqrt{10}\text{ (cm/s)};$$

$$v_1 = \omega\sqrt{\Delta l_2^2 - a^2} = 20\sqrt{10}\text{ (cm/s)}.$$

Áp dụng định luật bảo toàn động lượng ta có

$$m_1 v_0 = m_2 v_2 - m_1 v_1 \Rightarrow v_2 = \frac{v_0 + v_1}{m_2} m_1 = 15\sqrt{10}\text{ (cm/s)}.$$

Sau va chạm đầu tiên các vật dao động điều hòa với biên độ

$$A_1 = \Delta l_2 = 2\sqrt{2}\text{ (cm)}; \quad A_2 = \frac{v_2}{\omega} = 1,5\text{ (cm)}.$$

Chọn gốc tọa độ trùng với vị trí cân bằng của vật $(1)$, chiều dương từ $M$ tới $N$, gốc thời gian là lúc va chạm đầu tiên thì phương trình dao động của các vật có dạng

$$x_1 = 2\sqrt{2}\cos\left(10\sqrt{10}t + \frac{\pi}{4}\right)\text{ (cm)};$$

$$x_2 = 2 + 1,5\cos\left(10\sqrt{10}t - \frac{\pi}{2}\right)\text{ (cm)}.$$

Khi hai vật gặp nhau thì $x_1 = x_2$. Giải phương trình ẩn $t$ và lấy nghiệm $t$ nhỏ nhất ta được khoảng thời gian từ va chạm đầu tiên đến va chạm lần thứ hai là $t \approx 0,165\text{ s}. \quad \blacksquare$

**Nhận xét.** 1) Va chạm trong bài toán không phải va chạm tuyệt đối đàn hồi hay va chạm mềm. 2) Không có bạn nào giải đúng bài toán này.

*NGUYỄN XUÂN QUANG*

---

## Bài L2/416

**Đề bài.** *Cho đoạn mạch điện xoay chiều $R, L, C$ có hai đầu $A$ và $D$; $B$ là một điểm trên $AD$.*

- *a) Khi cho dòng điện qua mạch có cường độ $i = 10^{-3}\sin 1000t\text{ (A)}$ thì $u_{AB} = 1\sin 1000t\text{ (V)}$; $u_{BD} = \sqrt{3}\sin\left(1000t - \dfrac{\pi}{2}\right)\text{ (V)}$. Có thể viết $i = \dfrac{u_{AB}}{Z_{AB}}$, $i = \dfrac{u_{BD}}{Z_{BD}}$ được không? Tại sao?*
- *b) Cho dòng điện qua mạch có cường độ $i' = 10^{-3}\sin 2000t\text{ (A)}$ thì $u'_{AB} = \dfrac{2}{\sqrt{3}}\sin\left(2000t + \dfrac{\pi}{6}\right)\text{ (V)}$; $u'_{BD} = \dfrac{2}{\sqrt{3}}\sin\left(2000t + \dfrac{\pi}{2}\right)\text{ (V)}$. Tìm $u'_{AD}$.*
- *c) Trên $AB$ và $BD$ có những linh kiện gì? Xác định độ lớn của chúng. Vẽ sơ đồ mạch $AD$.*

**Lời giải.**

a) Do $u_{AB}$ cùng pha với $i$ nên $u_{AB} = i \cdot Z_{AB}$. Suy ra $i = \dfrac{u_{AB}}{Z_{AB}}$. Vì $u_{BD}$ không cùng pha với $i$ nên $i \ne \dfrac{u_{BD}}{Z_{BD}}$.

b) Trong trường hợp này ta có *giản đồ vectơ Fresnel* như hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/11-bai-l2-416-h1.svg' | relative_url }}" alt="Hình 1 bài L2/416 — Giản đồ vectơ Fresnel">
  <figcaption>Hình 1</figcaption>
</figure>

Từ giả thiết của bài toán và hình 1, ta có

$$U'_{0(AB)} = U'_{0(BD)} = \frac{2}{\sqrt{3}}\text{ (V)}, \quad \widehat{u'_{AB} O i} = \frac{\pi}{6}.$$

Suy ra $\widehat{u'_{BD} O u'_{AB}} = \dfrac{\pi}{2} - \dfrac{\pi}{6} = \dfrac{\pi}{3}$; $\widehat{u'_{BD} O u'_{AD}} = \widehat{u'_{AD} O u'_{AB}} = \widehat{u'_{AB} O i} = \dfrac{\pi}{6}$.

Do đó $U'_{0(AD)} = 2U'_{0(AB)} \cdot \cos\dfrac{\pi}{6} = 2\cdot\dfrac{2}{\sqrt{3}}\cdot\dfrac{\sqrt{3}}{2} = 2\text{ (V)}$.

Vậy ta tìm được $u'_{AD} = 2\sin\left(2000t + \dfrac{\pi}{3}\right)\text{ (V)}$.

c) Giả sử đoạn mạch $AB$ có $R_1, L_1, C_1$, đoạn mạch $BD$ có $R_2, L_2, C_2$.

- *Trường hợp $\omega = 1000\text{ (rad/s)}$.*

Trên đoạn $AB$ thì $u_{AB}$ cùng pha với $i$ nên $Z_{AB} = R_1 = \dfrac{U_{AB}}{I} = \dfrac{1}{10^{-3}} = 1000\text{ ($\Omega$)}$.

$$Z_{L_1} = Z_{C_1} \Rightarrow 1000 L_1 = \frac{1}{1000 C_1}, \quad \text{hay } L_1 C_1 = 10^{-6}. \quad (1)$$

Trên đoạn $BD$ thì $u_{BD}$ vuông pha với $i$ nên $R_2 = 0$. Vì $u_{BD}$ trễ pha hơn $i$ nên $Z_{L_2} < Z_{C_2}$, $Z_{BD} = Z_{C_2} - Z_{L_2}$.

$$Z_{BD} = \frac{U_{BD}}{I} = 1000\sqrt{3}\text{ ($\Omega$)}; \quad Z_{C_2} - Z_{L_2} = \frac{1}{1000 C_2} - 1000 L_2.$$

Suy ra $1000\sqrt{3} = \dfrac{1}{1000 C_2} - 1000 L_2$, hay

$$(L_2 + \sqrt{3})C_2 = 10^{-6}. \quad (2)$$

- *Trường hợp $\omega' = 2000\text{ (rad/s)}$.*

Trên đoạn mạch $BD$ thì $u'_{BD}$ vuông pha với $i'$ nên $R_2 = 0$. Do $u'_{BD}$ sớm pha hơn $i'$ nên $Z'_{L_2} > Z'_{C_2}$. Tương tự trường hợp trên, ta có

$$\frac{2000}{\sqrt{3}} = 2000 L_2 - \frac{1}{2000 C_2}, \quad \text{suy ra } \left(L_2 - \frac{1}{\sqrt{3}}\right)C_2 = 2,5 \cdot 10^{-7}. \quad (3)$$

Trên đoạn mạch $AB$, ta có

$$\tan\varphi'_{AB} = \frac{Z'_{L_1} - Z'_{C_1}}{R_1} = \frac{2000 L_1 - \dfrac{1}{2000 C_1}}{1000} = 2L_1 - \frac{0,5 \cdot 10^{-6}}{C_1}.$$

Ta lại có $\tan\varphi'_{AB} = \tan\dfrac{\pi}{6} = \dfrac{1}{\sqrt{3}}$. Suy ra

$$2L_1 - \frac{0,5 \cdot 10^{-6}}{C_1} = \frac{1}{\sqrt{3}}. \quad (4)$$

Từ (1) và (4) suy ra $L_1 \approx 0,3849\text{ (H)}$; $C_1 \approx 2,5982 \cdot 10^{-6}\text{ (F)}$.

Từ (2) và (3) suy ra $L_2 \approx 1,3472\text{ (H)}$; $C_2 \approx 0,3248 \cdot 10^{-6}\text{ (F)}$.

Hình 2 là sơ đồ mạch điện $AD$ *(tiếp tr. 27)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/11-bai-l2-416-h2.svg' | relative_url }}" alt="Hình 2 bài L2/416 — Sơ đồ mạch điện AD">
  <figcaption>Hình 2: Sơ đồ mạch điện $AD$</figcaption>
</figure>

**Nhận xét.** Có 7 bạn có lời giải tốt đến từ Phú Thọ, Đồng Tháp, Hải Dương, Hà Nam, Thái Bình và Nam Định.

*NGUYỄN VĂN THUẬN*
