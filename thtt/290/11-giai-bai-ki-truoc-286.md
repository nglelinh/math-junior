---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 286)"
slug: "11-giai-bai-ki-truoc-286"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 290
month: "08"
year: 2001
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/290/11-giai-bai-ki-truoc-286/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/photos/header-giai-bai-ki-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/286

*Dãy số $u_1, u_2, \ldots, u_k$ được xác định như sau:*

$$u_n = \frac{1}{n(n+1)(n+2)(n+3)} \quad \text{với } n = 1, 2, \ldots, k.$$

*Đặt $S = u_1 + u_2 + \dots + u_k$. Chứng minh rằng: $18 < \dfrac{1}{S} \le 24$.*

**Lời giải.** Dễ thấy rằng $u_n > 0$ với $n = 1, 2, 3, \ldots$ nên với $k \ge 1$ thì $S \ge u_1 = \dfrac{1}{24} \Rightarrow \dfrac{1}{S} \le 24$ $(1)$.

Với bất kì $n \ge 1$ ta có:

$$u_n = \frac{1}{3} \cdot \frac{(n + 3) - n}{n(n+1)(n+2)(n+3)} = \frac{1}{3}\left(\frac{1}{n(n+1)(n+2)} - \frac{1}{(n+1)(n+2)(n+3)}\right).$$

Từ đó:

$$3S = \left(\frac{1}{1\cdot 2\cdot 3} - \frac{1}{2\cdot 3\cdot 4}\right) + \dots + \left(\frac{1}{k(k+1)(k+2)} - \frac{1}{(k+1)(k+2)(k+3)}\right) = \frac{1}{6} - \frac{1}{(k+1)(k+2)(k+3)} < \frac{1}{6}$$

$$\Rightarrow S < \frac{1}{18} \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $18 < \dfrac{1}{S} \le 24$.

**Nhận xét.** Bài toán tổng quát: Với $u_n = \dfrac{1}{n(n+1)\cdots(n+t)}$ ($t \ge 1$) và $S = \sum_{n=1}^k u_n$ thì $t! \cdot t < \dfrac{1}{S} \le (t+1)!$. *(Việt Hải)*

---

## Bài T2/286

*Giải phương trình $18x^2 - 18x\sqrt{x} - 17x - 8\sqrt{x} - 2 = 0$.*

**Lời giải** *(của Doãn Thị Kim Huế, 7C, THCS Phạm Huy Thông, Ân Thi, Hưng Yên)*.

Đặt $\sqrt{x} = t$ ($t \ge 0$) thì phương trình trở thành:

$$18t^4 - 18t^3 - 17t^2 - 8t - 2 = 0 \Leftrightarrow (3t^2 - 4t - 2)(6t^2 + 2t + 1) = 0.$$

Do $t \ge 0$ suy ra $6t^2 + 2t + 1 > 0$, nên $3t^2 - 4t - 2 = 0$. Phương trình có hai nghiệm $t_1 = \dfrac{2 + \sqrt{10}}{3}$ và $t_2 = \dfrac{2 - \sqrt{10}}{3} < 0$ (loại).

Vậy phương trình đã cho có nghiệm duy nhất là $x = \left(\dfrac{2 + \sqrt{10}}{3}\right)^2 = \dfrac{14 + 4\sqrt{10}}{9}$. *(Tố Nguyên)*

---

## Bài T3/286

*Chứng minh bất đẳng thức*

$$\sqrt{\frac{a+b}{c}} + \sqrt{\frac{b+c}{a}} + \sqrt{\frac{c+a}{b}} \ge 2\left(\sqrt{\frac{c}{a+b}} + \sqrt{\frac{a}{b+c}} + \sqrt{\frac{b}{a+c}}\right)$$

*trong đó $a, b, c$ là các số dương. Đẳng thức xảy ra khi nào?*

**Lời giải.** Không làm mất tính tổng quát, giả sử $a \ge b \ge c > 0$ $(1)$. Khi đó ta có:

$$\frac{1}{\sqrt{c(a+b)}} \ge \frac{1}{\sqrt{b(a+c)}} \ge \frac{1}{\sqrt{a(b+c)}} > 0 \qquad (2)$$

và $a + b - 2c \ge a + c - 2b \ge b + c - 2a$ $(3)$. Từ $(1)$ và $(2)$ ta có:

$$(a - b)\left(\frac{1}{\sqrt{b(a+c)}} - \frac{1}{\sqrt{a(b+c)}}\right) \ge 0, \quad (a - c)\left(\frac{1}{\sqrt{c(a+b)}} - \frac{1}{\sqrt{a(b+c)}}\right) \ge 0, \quad (b - c)\left(\frac{1}{\sqrt{c(a+b)}} - \frac{1}{\sqrt{b(a+c)}}\right) \ge 0.$$

Cộng từng vế 3 bất đẳng thức trên ta có:

$$\frac{a + b - 2c}{\sqrt{c(a+b)}} + \frac{b + c - 2a}{\sqrt{a(b+c)}} + \frac{a + c - 2b}{\sqrt{b(a+c)}} \ge 0$$

$$\Leftrightarrow \left(\sqrt{\frac{a+b}{c}} - 2\sqrt{\frac{c}{a+b}}\right) + \left(\sqrt{\frac{b+c}{a}} - 2\sqrt{\frac{a}{b+c}}\right) + \left(\sqrt{\frac{a+c}{b}} - 2\sqrt{\frac{b}{a+c}}\right) \ge 0 \quad (\text{đpcm}).$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

**Nhận xét.** Bạn Huỳnh Thị Thùy Lam (Phú Yên) còn chứng minh được bài toán tổng quát: với $n$ số dương $a_1, \ldots, a_n$ ($n \ge 2$) và $S = \sum_{i=1}^n a_i$, ta có $\sum_{i=1}^n \sqrt{\dfrac{S - a_i}{a_i}} \ge (n - 1)\sum_{i=1}^n \sqrt{\dfrac{a_i}{S - a_i}}$. *(Mai Thế Duy)*

---

## Bài T4/286

*Cho hình vuông $ABCD$. Trên các cạnh $CB$ và $CD$ lần lượt lấy các điểm $E$ và $F$ sao cho $\dfrac{BE}{BC} = k$ và $\dfrac{DF}{DC} = \dfrac{1-k}{1+k}$ với $0 < k < 1$. Đoạn thẳng $BD$ cắt $AE$ và $AF$ tại $H$ và $G$ tương ứng. Đường vuông góc với $EF$ kẻ từ $A$ cắt $BD$ tại $P$. Chứng minh rằng $\dfrac{PG}{PH} = \dfrac{DG}{BH}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/t4-286.svg' | relative_url }}" alt="Hình vẽ bài T4/286">
  <figcaption>Hình vẽ bài T4/286</figcaption>
</figure>

**Lời giải.** Trên $CD$ kéo dài lấy điểm $I$ sao cho $DI = BE$. Ta có $\triangle ADI = \triangle ABE$, từ đó suy ra $\widehat{IAE} = 90^\circ$, $AI = AE$ hay $\triangle IAE$ vuông cân. Từ giả thiết suy ra $\dfrac{DF}{DC} = \dfrac{1 - k}{1 + k} = \dfrac{EC}{CI}$. Do $DC = DA$ nên $\dfrac{DF}{DA} = \dfrac{EC}{CI}$, từ đó $\triangle DAF \sim \triangle CIE \Rightarrow \widehat{AFD} = \widehat{IEC}$.

Gọi giao điểm của $EI$ và $AF$ là $G'$, ta có $G'ECF$ là tứ giác nội tiếp, từ đó $\widehat{EG'F} = 90^\circ$ tức $AG' \perp EI$. Suy ra $AG' = \dfrac{1}{2}IE = G'C$, chứng tỏ $G' \in BD$, vậy $G' \equiv G$.

Ta có $\widehat{EAF} = 45^\circ = \widehat{BDC}$ nên tứ giác $AHFD$ nội tiếp, suy ra $\widehat{AHF} = 90^\circ$ tức $FH \perp AE$, nên các đường cao $AK, EG, FH$ đồng quy tại trực tâm $O$ của $\triangle AFE$.

Ta có các tứ giác $OGFK, OHEK, FGHE$ nội tiếp, suy ra $\widehat{GKP} = \widehat{GFH} = \widehat{GEH} = \widehat{PKH}$, tức $KP$ là phân giác của $\triangle GKH$. Vậy $\dfrac{PG}{PH} = \dfrac{KG}{KH}$ $(1)$.

Lại có $\triangle AFI = \triangle AFE$ nên $IF = EF$, $\widehat{AFI} = \widehat{AFE}$ và $\widehat{AIF} = \widehat{AEF} = \widehat{AEB}$. Do $\widehat{AFD} = \widehat{AFK}$ suy ra $\triangle AFD = \triangle AFK$, suy ra $DF = FK$. Suy tiếp ra $BE = DI = EK$ và $DG = GK$ $(2)$. Mặt khác $\triangle HEK = \triangle HEB$ nên $HK = HB$ $(3)$. Từ $(1), (2), (3)$ ta được $\dfrac{PG}{PH} = \dfrac{DG}{BH}$. *(Vũ Kim Thủy)*

---

## Bài T5/286

*Ta gọi đường chéo chính của một lục giác lồi là đoạn thẳng nối hai đỉnh và chia lục giác thành hai tứ giác. Chứng minh rằng:*  
*a) Với bất kì lục giác lồi có độ dài các cạnh đều bằng $1$ thì tồn tại đường chéo chính có độ dài không lớn hơn $2$.*  
*b) Với bất kì lục giác lồi có độ dài các cạnh đều bằng $1$ thì tồn tại đường chéo chính có độ dài lớn hơn $\sqrt{3}$.*

**Lời giải** *(dựa theo bài của Lê Đình Huy, 8A, THCS Nguyễn Trãi, Nam Sách, Hải Dương)*.

Xét lục giác lồi $ABCDEF$. Tổng các góc trong của lục giác bằng $720^\circ$. Trong ba cặp góc $(\widehat{A}, \widehat{B})$, $(\widehat{C}, \widehat{D})$ và $(\widehat{E}, \widehat{F})$, tồn tại một cặp góc có tổng không lớn hơn $240^\circ$ (nhưng lớn hơn $180^\circ$), và tồn tại một cặp góc có tổng không nhỏ hơn $240^\circ$.

**a)** Giả sử $\widehat{A} + \widehat{B} \le 240^\circ$. Ta chứng minh đường chéo chính $CF \le 2$ (Hình 1). Dựng hình thoi $ABIF$, ta có $\widehat{IBC} = \widehat{B} - (180^\circ - \widehat{A}) = (\widehat{A} + \widehat{B}) - 180^\circ \le 60^\circ$. Do $\triangle IBC$ cân nên $IC \le BC = 1$. Cuối cùng $CF \le IC + IF \le 1 + 1 = 2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/t5-286-hinh1.svg' | relative_url }}" alt="Hình 1 — Bài T5/286 phần a">
  <figcaption>Hình 1</figcaption>
</figure>

**b)** Giả sử $\widehat{A} + \widehat{B} \ge 240^\circ$, ta chứng minh đường chéo chính $CF > \sqrt{3}$ (Hình 2). Kéo dài $FA$ và $CB$ cắt nhau tại $J$. Đặt $AJ = a, BJ = b, \widehat{AJB} = \alpha$. Trong $\triangle AJB$ ta có $1 = AB^2 = a^2 + b^2 - 2ab\cos\alpha$. Từ giả thiết $\widehat{A} + \widehat{B} \ge 240^\circ$ suy ra $\alpha \ge 60^\circ$ và $\cos\alpha \le \dfrac{1}{2}$. Xét $\triangle FJC$:

$$\begin{aligned}
CF^2 &= JF^2 + JC^2 - 2JF \cdot JC \cdot \cos\alpha \\
&= (a + 1)^2 + (b + 1)^2 - 2(a + 1)(b + 1)\cos\alpha \\
&= (a^2 + b^2 - 2ab\cos\alpha) + (2 + 2a + 2b) - 2(a + b + 1)\cos\alpha \\
&\ge 3 + 2a + 2b - (a + b + 1) = 3 + (a + b - 1) > 3.
\end{aligned}$$

Vậy $CF > \sqrt{3}$. *(Nguyễn Huy Đoan)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/t5-286-hinh2.svg' | relative_url }}" alt="Hình 2 — Bài T5/286 phần b">
  <figcaption>Hình 2</figcaption>
</figure>

---

## Bài T6/286

*Xét dãy số $(u_n)$ ($n = 1, 2, 3, \ldots$) được xác định bởi: $u_1 = 2$, $u_n = 3u_{n-1} + 2n^3 - 9n^2 + 9n - 3$ với $n = 2, 3, \ldots$ Chứng minh rằng với mỗi số nguyên tố $p$ thì $2000 \cdot \sum_{i=1}^{p-1} u_i$ chia hết cho $p$.*

**Lời giải.** Từ giả thiết ta có:

$$u_n + n^3 = 3\bigl(u_{n-1} + (n - 1)^3\bigr) = \dots = 3^{n-1}(u_1 + 1^3) = 3^n \Rightarrow u_n = 3^n - n^3 \quad (\forall n \ge 1).$$

Với $p = 2$ có $u_1 = 2 \;\vdots\; 2$. Với $p$ là số nguyên tố lẻ:

$$\sum_{i=1}^{p-1} u_i = \left(3 + 3^2 + \dots + 3^{p-1}\right) - \left(1^3 + 2^3 + \dots + (p - 1)^3\right).$$

Do với mọi $i = 1, \ldots, p - 1$ có $(i^3 + (p - i)^3) \;\vdots\; p$ nên $1^3 + 2^3 + \dots + (p - 1)^3 = \dfrac{1}{2}\sum_{i=1}^{p-1}(i^3 + (p - i)^3) \;\vdots\; p$. Trong khi đó $3 + 3^2 + \dots + 3^{p-1} = \dfrac{3^p - 3}{2} \;\vdots\; p$ theo định lí nhỏ Fermat. Vậy $\sum_{i=1}^{p-1} u_i \;\vdots\; p$, nói riêng $2000\sum_{i=1}^{p-1} u_i \;\vdots\; p$. *(Nguyễn Minh Đức)*

---

## Bài T7/286

*Xét phương trình $a\cos x + b\sin 2x + c\cos 3x = x$.*  
*a) Chứng minh rằng với bất kì các số thực $a, b, c$ thì phương trình trên có nghiệm trong đoạn $\left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$.*  
*b) Chứng minh rằng có các số thực $a, b, c$ mà phương trình trên không có nghiệm trong đoạn $[u, v]$, trong đó $-\dfrac{\pi}{2} \le u \le v \le \dfrac{\pi}{2}$ nhưng $[u, v] \ne \left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$.*

**Lời giải.**

a) Xét $f(x) = a\cos x + b\sin 2x + c\cos 3x - x$ liên tục trên $\mathbb{R}$. Ta có $f\left(-\dfrac{\pi}{2}\right) = \dfrac{\pi}{2} > 0$ và $f\left(\dfrac{\pi}{2}\right) = -\dfrac{\pi}{2} < 0$, nên phương trình có nghiệm trong $\left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$ theo định lí Bônxanô – Côsi.

b) Xét với $a > 0$, $b = c = 0$. Khi đó $f(x) = a\cos x - x$ và $f'(x) = -a\sin x - 1$. Ta có $f(x) > 0$ với $-\dfrac{\pi}{2} \le x \le 0$. Vì $f'(x) < 0$ với $0 < x \le \dfrac{\pi}{2}$ nên $f(x)$ nghịch biến trên $\left[0, \dfrac{\pi}{2}\right]$, mà $f(0) = a > 0$, $f\left(\dfrac{\pi}{2}\right) = -\dfrac{\pi}{2} < 0$, nên $f(x) = 0$ có nghiệm duy nhất trong $\left(0; \dfrac{\pi}{2}\right)$. Chọn $\alpha \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right) \setminus [u, v]$ (nếu $v < \frac{\pi}{2}$ chọn $\alpha \in (v, \frac{\pi}{2})$ và $a = \frac{\alpha}{\cos\alpha} > 0$; trường hợp $u > -\frac{\pi}{2}$ chọn đối xứng với $a < 0$). Khi đó $f(x) = 0$ có nghiệm duy nhất $x = \alpha \notin [u, v]$. *(Nguyễn Văn Mậu)*

---

## Bài T8/286

*Cho tam giác $ABC$ không có góc tù. Chứng minh rằng:*

$$\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} + \tan\frac{A}{2}\tan\frac{B}{2}\tan\frac{C}{2} \ge \frac{10\sqrt{3}}{9}.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải** *(của Trần Anh Hoàng, 11T, PTNK ĐHQG TP. HCM)*.

Đặt $a = \tan\dfrac{A}{2}$, $b = \tan\dfrac{B}{2}$, $c = \tan\dfrac{C}{2}$. Vì $A, B, C$ không tù nên $0 \le a, b, c \le 1$, $ab + bc + ca = 1$ và $a + b + c \ge \sqrt{3}$. Áp dụng BĐT Cauchy cho ba số $1 - a, 1 - b, 1 - c \ge 0$:

$$(1 - a)(1 - b)(1 - c) \le \left[1 - \frac{a + b + c}{3}\right]^3 \le \left(1 - \frac{\sqrt{3}}{3}\right)^3.$$

Lại có $(1 - a)(1 - b)(1 - c) = 1 + (ab + bc + ca) - (a + b + c + abc) = 2 - (a + b + c + abc)$. Suy ra:

$$a + b + c + abc \ge 2 - \left(1 - \frac{\sqrt{3}}{3}\right)^3 = \frac{10\sqrt{3}}{9}.$$

Dấu bằng xảy ra khi và chỉ khi $\triangle ABC$ đều. *(Đặng Hùng Thắng)*

---

## Bài T9/286

*Cho tam giác $ABC$ không có góc tù và mỗi góc không nhỏ hơn $\dfrac{\pi}{4}$. Chứng minh rằng:*

$$\cot A + \cot B + \cot C + 3\cot A \cot B \cot C \le 4(2 - \sqrt{2}).$$

**Lời giải** *(của Phan Thành Nam, 10T2, THPT chuyên Lương Văn Chánh, Phú Yên)*.

Giả sử $A = \min\{A, B, C\} \Rightarrow \dfrac{\pi}{4} \le A \le \dfrac{\pi}{3}$. Đặt $S = \cot A + \cot B + \cot C + 3\cot A \cot B \cot C$. Dùng đẳng thức $\cot B \cot C = 1 - \cot A(\cot B + \cot C)$ ta có:

$$S = 4\cot A + (1 - 3\cot^2 A)(\cot B + \cot C).$$

Vì $A \le \dfrac{\pi}{3} \Rightarrow 1 - 3\cot^2 A \le 0$. Vì $B, C \le \dfrac{\pi}{2}$ nên $\cot B + \cot C \ge 2\cot\dfrac{B+C}{2} = 2\tan\dfrac{A}{2}$. Vậy:

$$S \le 4\cot A + (1 - 3\cot^2 A)\cdot 2\tan\frac{A}{2} = \frac{4 - 3\left(1 - \tan\dfrac{A}{2}\right)^2}{2\tan\dfrac{A}{2}}.$$

Xét hàm $f(x) = \dfrac{4 - 3(1 - x)^2}{2x}$ trên $\left[\sqrt{2} - 1,\; \dfrac{1}{\sqrt{3}}\right]$. Ta có $f'(x) = -\dfrac{(3x^2 - 1)^2}{2x^2} \le 0$ nên $f(x)$ nghịch biến. Do $\sqrt{2} - 1 \le \tan\dfrac{A}{2} \le \dfrac{1}{\sqrt{3}}$ nên

$$S \le f\left(\tan\frac{A}{2}\right) \le f(\sqrt{2} - 1) = 4(2 - \sqrt{2}).$$

Đẳng thức xảy ra $\Leftrightarrow B = C = \dfrac{3\pi}{8}$ và $A = \dfrac{\pi}{4}$. *(Nguyễn Minh Hà)*

---

## Bài T10/286

*Cho tứ diện $ABCD$ có các cặp cạnh đối diện bằng nhau. Gọi $E$ là tiếp điểm của mặt $(BCD)$ và mặt cầu tâm $O$ nội tiếp tứ diện. Gọi $K$ là tiếp điểm của mặt $(BCD)$ và mặt cầu bàng tiếp tứ diện ứng với đỉnh $A$. Chứng minh rằng:*  
*a) $K$ là trực tâm của tam giác $BCD$.*  
*b) $FA = 2EF$ trong đó $F$ là giao điểm của $AE$ và $KO$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/t10-286.svg' | relative_url }}" alt="Hình vẽ bài T10/286">
  <figcaption>Hình vẽ bài T10/286</figcaption>
</figure>

**Lời giải.**

a) Tứ diện $ABCD$ là tứ diện gần đều nên tâm mặt cầu nội tiếp $O$ cũng là tâm mặt cầu ngoại tiếp và trọng tâm tứ diện. Suy ra $E$ là tâm đường tròn ngoại tiếp $\triangle BCD$. Gọi $O_1$ là tâm mặt cầu bàng tiếp góc tam diện đỉnh $A$, thì $A, O, O_1$ thẳng hàng. Hai đường song song $OE$ và $O_1K$ xác định mặt phẳng vuông góc với $(BCD)$ theo giao tuyến $EK$. Gọi $G = AO \cap (BCD)$ thì $G \in EK$ và $G$ là trọng tâm $\triangle BCD$.

Dựng tiếp diện $(PQR)$ của mặt cầu $(O, r)$ song song với $(BCD)$, tiếp xúc tại $S$ (nên $SE$ là đường kính). Phép vị tự tâm $A$ tỉ số $k = \dfrac{r_A}{r}$ biến $(O, r)$ thành $(O_1, r_A)$ và $S$ thành $K$. Áp dụng định lí Mênêlauyt cho $\triangle EGO$ với cát tuyến $ASK$:

$$\frac{\overline{AG}}{\overline{AO}} \cdot \frac{\overline{SO}}{\overline{SE}} \cdot \frac{\overline{KE}}{\overline{KG}} = 1 \Rightarrow \frac{\overline{KG}}{\overline{KE}} = \frac{4}{3} \cdot \frac{1}{2} = \frac{2}{3} \Rightarrow \overrightarrow{EK} = 3\overrightarrow{EG} \qquad (1)$$

Vì $G$ là trọng tâm và $E$ là tâm ngoại tiếp $\triangle BCD$, hệ thức véctơ $(1)$ chứng tỏ $K$ là trực tâm $\triangle BCD$ (đồng thời $r_A = 2r$).

*(Cách 2 ngắn gọn cho phần a của Ngô Xuân Bách: Từ công thức thể tích $3V = 4S_0 r = 2S_0 r_A \Rightarrow r_A = 2r$, rồi theo định lí Talét $\dfrac{EG}{GK} = \dfrac{OE}{O_1K} = \dfrac{1}{2} \Rightarrow \overrightarrow{EK} = 3\overrightarrow{EG}$.)*

b) Áp dụng định lí Mênêlauyt cho $\triangle AEG$ với cát tuyến $KOF$:

$$\frac{\overline{KE}}{\overline{KG}} \cdot \frac{\overline{OG}}{\overline{OA}} \cdot \frac{\overline{FA}}{\overline{FE}} = 1 \Rightarrow \frac{\overline{FE}}{\overline{FA}} = \frac{3}{2} \cdot \left(-\frac{1}{3}\right) = -\frac{1}{2} \Rightarrow AF = 2EF \quad (\text{đpcm}).$$

*(Nguyễn Đăng Phát)*

---

## Bài L1/286

*Một sợi dây xích dài $L = 1{,}09\text{ m}$ (bản in đề ghi nhầm cm) được đặt trên mặt bàn nằm ngang. Truyền cho xích vận tốc ban đầu $v_0 = 6\text{ cm/s}$ dọc theo chiều dài của nó thì nó sẽ tuột dần khỏi mặt bàn. Hỏi sau bao lâu (kể từ lúc đầu $A$ của xích rời khỏi mặt bàn) toàn bộ sợi dây xích sẽ rời khỏi mặt bàn và tính vận tốc $v$ của xích lúc đó. Cho $g = 9{,}81\text{ m/s}^2$ và bỏ qua mọi ma sát.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/l1-286.svg' | relative_url }}" alt="Hình vẽ bài L1/286">
  <figcaption>Hình vẽ bài L1/286</figcaption>
</figure>

**Hướng dẫn giải.** Kí hiệu $y$ là độ dài đoạn xích thõng xuống lúc $t$. Áp dụng định luật II Niutơn:

$$y'' = \frac{\mu y g}{\mu L} = \frac{g}{L}y.$$

Đặt $k^2 = \dfrac{g}{L} = 9 \Rightarrow k = 3$ (với $L = 1{,}09\text{ m}$). Nghiệm tổng quát $y = c_1 e^{kt} + c_2 e^{-kt}$. Với điều kiện đầu $y(0) = 0$, $y'(0) = v_0 = 0{,}06\text{ m/s}$ ta được:

$$y = 10^{-2}\left(e^{3t} - e^{-3t}\right).$$

Đặt $Y = 50y$, $X = 3t$ rút ra $X = \ln\left(Y + \sqrt{Y^2 + 1}\right)$. Khi toàn bộ dây xích rời khỏi mặt bàn ($y = L = 1{,}09\text{ m}$), ta tính được $t \approx 1{,}56\text{ s}$ và $v_c = 3{,}27\text{ m/s}$ (trường hợp $L = 1{,}09\text{ cm}$ như bản in đề thì $t \approx 0{,}08\text{ s}$ và $v_c \approx 0{,}332\text{ m/s}$). *(Mai Anh)*

---

## Bài L2/286

*Một hệ thống gồm $2N$ lưới kim loại giống nhau đặt song song, cách đều nhau khoảng $d$ ($d$ rất nhỏ so với kích thước mỗi lưới), diện tích mỗi lưới là $S$, tích điện lần lượt là $-Q, Q, -Q, \ldots, Q$. Một êlectrôn $e$ chui vào hệ thống từ tấm lưới thứ nhất với vận tốc ban đầu $v_0$ hợp với pháp tuyến góc $\alpha$. Xác định độ lớn và hướng vận tốc của êlectrôn khi ra khỏi hệ thống (bỏ qua trọng lực).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/l2-286.svg' | relative_url }}" alt="Hình vẽ bài L2/286">
  <figcaption>Hình vẽ bài L2/286</figcaption>
</figure>

**Hướng dẫn giải.** Cường độ điện trường giữa hai lưới $1\text{–}2,\; 3\text{–}4, \ldots$ là $E = \dfrac{Q}{\varepsilon_0 S}$ (còn giữa $2\text{–}3,\; 4\text{–}5, \ldots$ bằng $0$). Hiệu điện thế giữa lưới $1$ và lưới $2N$ là $U = N E d = \dfrac{NQd}{\varepsilon_0 S}$. Áp dụng định luật bảo toàn năng lượng:

$$\frac{mv_0^2}{2} + eU = \frac{mv^2}{2} \Rightarrow v = \sqrt{v_0^2 + \frac{2NeQd}{m\varepsilon_0 S}} \qquad (1)$$

Thành phần vận tốc vuông góc với $\vec{E}$ không đổi nên $v_0 \sin\alpha = v\sin\beta \Rightarrow \sin\beta = \dfrac{v_0 \sin\alpha}{v}$ với $v$ xác định bởi $(1)$. *(Mai Anh)*
