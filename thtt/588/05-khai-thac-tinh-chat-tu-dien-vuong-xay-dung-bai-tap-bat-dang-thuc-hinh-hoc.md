---
layout: thtt_article
title: "Khai thác một tính chất của tứ diện vuông trong việc xây dựng bài tập bất đẳng thức hình học"
slug: "khai-thac-tinh-chat-tu-dien-vuong-xay-dung-bai-tap-bat-dang-thuc-hinh-hoc"
section: "Diễn đàn dạy học Toán"
author: "Phạm Duy Khánh – Nguyễn Thị Thùy Linh (GV THPT Quỳ Châu, Nghệ An)"
issue: 588
month: 6
year: 2026
magazine_pages: "15–19"
pages: "15–19"
lang: vi
permalink: /thtt/588/khai-thac-tinh-chat-tu-dien-vuong-xay-dung-bai-tap-bat-dang-thuc-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Tứ diện vuông là một khái niệm quen thuộc trong hình học không gian. Ngoài việc áp dụng tính chất của nó vào giải toán thì việc khai thác sâu tính chất đó vào sáng tạo các bài toán mới là hết sức quan trọng. Trong bài viết này tác giả khai thác một tính chất của tứ diện vuông trong việc tìm ra bài toán mới. Điều đó thể hiện qua nội dung sau:

*Cho tứ diện $$OABC$$ có $$OA, OB, OC$$ đôi một vuông góc, đường cao $$OH$$. Đặt $$OA = a$$, $$OB = b$$, $$OC = c$$, $$OH = h$$ và $$S_{\triangle OAB} = S_1$$, $$S_{\triangle OBC} = S_2$$, $$S_{\triangle OCA} = S_3$$, $$S_{\triangle ABC} = S_4$$. Gọi $$r$$ là bán kính mặt cầu nội tiếp tứ diện $$OABC$$, $$V$$ là thể tích khối chóp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/figures/art05-fig01.svg' | relative_url }}" alt="Tứ diện vuông OABC và đường cao OH">
</figure>

Bây giờ ta sẽ tìm các bài toán bất đẳng thức (BĐT) hình học liên quan đến các đại lượng đã nêu. Ta có đẳng thức quen thuộc sau:

$$\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2} + \frac{1}{OC^2}$$

hay

$$\frac{1}{h^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \Leftrightarrow \frac{3}{h^2} = 3\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) \ge \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 \Leftrightarrow \frac{\sqrt{3}}{h} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.$$

Ta có bài toán sau:

**Bài toán 1.** $$\dfrac{\sqrt{3}}{h} \ge \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$$.

Áp dụng BĐT Schwarz ta có:

$$\frac{\sqrt{3}}{h} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{9}{a + b + c} \Leftrightarrow a + b + c \ge 3\sqrt{3}h.$$

**Bài toán 2.** $$a + b + c \ge 3\sqrt{3}h$$.

Gọi $$I$$ là tâm mặt cầu nội tiếp hình chóp, đặt $$V_{IOAB} = V_1$$, $$V_{IOBC} = V_2$$, $$V_{IOCA} = V_3$$, $$V_{IABC} = V_4$$:

$$r = \frac{3V_1}{S_1} = \frac{3V_2}{S_2} = \frac{3V_3}{S_3} = \frac{3V_4}{S_4} = \frac{3V_1 + 3V_2 + 3V_3 + 3V_4}{S_1 + S_2 + S_3 + S_4} = \frac{3V}{S_1 + S_2 + S_3 + S_4} \quad (1).$$

Mặt khác ta có:

$$\frac{1}{h^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \Leftrightarrow \left(\frac{abc}{h}\right)^2 = (ab)^2 + (bc)^2 + (ca)^2 \Leftrightarrow S_4^2 = S_1^2 + S_2^2 + S_3^2 \quad (2).$$

Áp dụng BĐT Bunyakovsky ta có $$S_4 \ge \dfrac{S_1 + S_2 + S_3}{\sqrt{3}}$$. Ta có bài toán:

**Bài toán 3.** $$S_4 \ge \dfrac{S_1 + S_2 + S_3}{\sqrt{3}}$$.

Áp dụng bài toán 3 vào đẳng thức (1) ta có:

$$r \ge \frac{3V}{\sqrt{3}S_4 + S_4} \Leftrightarrow r \ge \frac{1}{\sqrt{3} + 1} \cdot \frac{3V}{S_4} = \frac{1}{\sqrt{3} + 1} h.$$

**Bài toán 4.** $$r \ge \dfrac{1}{\sqrt{3} + 1} h$$.

Lại áp dụng bài toán 3 vào đẳng thức (1) theo chiều ngược lại ta có:

$$r \le \frac{3V}{S_1 + S_2 + S_3 + \dfrac{S_1 + S_2 + S_3}{\sqrt{3}}} = \frac{3\sqrt{3}V}{(\sqrt{3} + 1)(S_1 + S_2 + S_3)} = \frac{6\sqrt{3}V}{(\sqrt{3} + 1)(2S_1 + 2S_2 + 2S_3)} = \frac{\sqrt{3}abc}{(\sqrt{3} + 1)(ab + bc + ca)}$$

$$\Leftrightarrow \frac{1}{r} \ge \frac{\sqrt{3} + 1}{\sqrt{3}}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

Ta có bài toán:

**Bài toán 5 (TH&TT, T5.2019).** $$\dfrac{1}{r} \ge \dfrac{\sqrt{3} + 1}{\sqrt{3}}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$$.

BĐT trong bài toán 5 tương đương với $$\dfrac{1}{r} \ge \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{\sqrt{3}}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$$.

Áp dụng BĐT Schwarz ta có:

$$\frac{1}{r} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{3\sqrt{3}}{a + b + c}.$$

Ta có bài toán:

**Bài toán 6 (TH&TT, 1998).** $$\dfrac{1}{r} \ge \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{3\sqrt{3}}{a + b + c}$$.

Áp dụng BĐT Cauchy cho vế phải BĐT trong bài toán 5 ta có:

$$\frac{1}{r} \ge \frac{\sqrt{3} + 1}{\sqrt{3}} \cdot \frac{9}{a + b + c} \Leftrightarrow a + b + c \ge 3\sqrt{3}(\sqrt{3} + 1)r.$$

Ta có bài toán:

**Bài toán 7.** $$a + b + c \ge 3\sqrt{3}(\sqrt{3} + 1)r$$.

Ta có:

$$\frac{1}{h^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \ge \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \Leftrightarrow \frac{2}{h^2} \ge \frac{1}{S_1} + \frac{1}{S_2} + \frac{1}{S_3}.$$

Ta có bài toán:

**Bài toán 8.** $$\dfrac{2}{h^2} \ge \dfrac{1}{S_1} + \dfrac{1}{S_2} + \dfrac{1}{S_3}$$.

Áp dụng BĐT Cauchy cho vế phải của BĐT trong Bài toán 8 ta có:

$$\frac{2}{h^2} \ge \frac{1}{S_1} + \frac{1}{S_2} + \frac{1}{S_3} \ge \frac{9}{S_1 + S_2 + S_3} \Leftrightarrow \frac{h^2}{S_1 + S_2 + S_3} \le \frac{2}{9}.$$

Ta có bài toán sau:

**Bài toán 9 (Đề đề nghị Olympic 30-4-2010).** $$\dfrac{h^2}{S_1 + S_2 + S_3} \le \dfrac{2}{9}$$.

Áp dụng BĐT trong bài toán 3 vào bài toán 9 ta có:

$$\frac{2}{9} \ge \frac{h^2}{\sqrt{3}S_4} \Leftrightarrow S_4 \ge \frac{3\sqrt{3}}{2} h^2 \Leftrightarrow V \ge \frac{\sqrt{3}}{2} h^3.$$

Ta có bài toán sau:

**Bài toán 10.** $$V \ge \dfrac{\sqrt{3}}{2} h^3$$.

Từ đẳng thức (2) ta có thể sáng tạo ra các BĐT về $$S_1, S_2, S_3, S_4$$ thông qua các BĐT đại số, chẳng hạn ta có bài toán:

*Cho $$x, y, z > 0$$, chứng minh rằng* $$\dfrac{x}{2x + y + z} + \dfrac{y}{x + 2y + z} + \dfrac{z}{x + y + 2z} \le \dfrac{3}{4}$$.

Thật vậy:

$$\text{VT} \le \frac{1}{4}\left(\frac{x}{x + y} + \frac{x}{x + z} + \frac{y}{y + z} + \frac{y}{y + x} + \frac{z}{z + x} + \frac{z}{z + y}\right) = \frac{3}{4}.$$

Đặt $$x = S_1^2, y = S_2^2, z = S_3^2$$, thay vào BĐT vừa chứng minh ta có bài toán sau:

**Bài toán 11 (Đề thi đề nghị Olympic 30-4-2010).**

$$\frac{S_1^2}{S_4^2 + S_1^2} + \frac{S_2^2}{S_4^2 + S_2^2} + \frac{S_3^2}{S_4^2 + S_3^2} \le \frac{3}{4}.$$

Ta có bài toán với lời giải tương tự nhưng ở dạng tổng quát:

*Cho $$x, y, z > 0, n \in \mathbb{N}^*$$. Chứng minh rằng:*

$$\frac{xy}{(n + 2)x + (n + 1)y + nz} + \frac{yz}{(n + 2)y + (n + 1)z + nx} + \frac{zx}{(n + 2)z + (n + 1)x + ny} \le \frac{x + y + z}{3(n + 1)}.$$

Thật vậy:

$$\frac{xy}{(n + 2)x + (n + 1)y + nz} = \frac{xy}{n(x + y + z) + 2x + y} \le \frac{1}{(n + 1)^2}\left(\underbrace{\frac{xy}{x + y + z} + \dots + \frac{xy}{x + y + z}}_{n} + \frac{xy}{2x + y}\right)$$

$$= \frac{1}{(n + 1)^2}\left(\frac{nxy}{x + y + z} + \frac{xy}{x + x + y}\right) \le \frac{1}{(n + 1)^2}\left[\frac{nxy}{x + y + z} + \frac{1}{9}\left(\frac{xy}{x} + \frac{xy}{x} + \frac{xy}{y}\right)\right] = \frac{nxy}{(n + 1)^2(x + y + z)} + \frac{2y + x}{9(n + 1)^2}.$$

Tương tự cho các trường hợp còn lại ta có:

$$\text{VT} \le \frac{n(xy + yz + zx)}{(n + 1)^2(x + y + z)} + \frac{x + y + z}{3(n + 1)^2} \le \frac{n(x + y + z)^2}{3(n + 1)^2(x + y + z)} + \frac{x + y + z}{3(n + 1)^2} = \frac{x + y + z}{3(n + 1)} \quad (\text{đpcm}).$$

Đặt $$S_1^2 = x, S_2^2 = y, S_3^2 = z$$, suy ra $$S_4^2 = x + y + z$$, ta có bài toán sau:

**Bài toán 12.**

$$\frac{(S_1 S_2)^2}{nS_4^2 + 2S_1^2 + S_2^2} + \frac{(S_2 S_3)^2}{nS_4^2 + 2S_2^2 + S_3^2} + \frac{(S_3 S_1)^2}{nS_4^2 + 2S_3^2 + S_1^2} \le \frac{S_4^2}{3(n + 1)}.$$

Dễ dàng thấy rằng $$\triangle BON$$ là tam giác vuông từ đó suy ra $$\triangle OHN \sim \triangle BHO$$ và ta có:

$$\frac{NH}{HO} = \frac{HO}{HB} \Leftrightarrow NH \cdot HB = OH^2 \Leftrightarrow \frac{1}{HN \cdot HB} = \frac{1}{OH^2}.$$

Tương tự ta cũng có $$\dfrac{1}{HM \cdot HA} = \dfrac{1}{OH^2}$$, $$\dfrac{1}{HP \cdot HC} = \dfrac{1}{OH^2}$$. Do đó:

$$\frac{1}{HM \cdot HA} + \frac{1}{HN \cdot HB} + \frac{1}{HP \cdot HC} = \frac{3}{OH^2} = \frac{3}{h^2}.$$

Ta có các đánh giá:

$$\frac{3}{h^2} \ge \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 \qquad \text{và} \qquad \frac{3}{h^2} \ge 3\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right) = \frac{3}{2}\left(\frac{1}{S_1} + \frac{1}{S_2} + \frac{1}{S_3}\right).$$

Ta có bài toán sau:

**Bài toán 13.**

a) $$\dfrac{1}{HM \cdot HA} + \dfrac{1}{HN \cdot HB} + \dfrac{1}{HP \cdot HC} \ge \left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)^2$$;

b) $$\dfrac{1}{HM \cdot HA} + \dfrac{1}{HN \cdot HB} + \dfrac{1}{HP \cdot HC} \ge \dfrac{3}{2}\left(\dfrac{1}{S_1} + \dfrac{1}{S_2} + \dfrac{1}{S_3}\right)$$.

Áp dụng bài toán 4 ta có $$r \ge \dfrac{1}{\sqrt{3} + 1} h \Leftrightarrow \dfrac{1}{h^2} \ge \dfrac{1}{(\sqrt{3} + 1)^2} \cdot \dfrac{1}{r^2}$$. Ta có bài toán:

**Bài toán 14.**

$$\frac{1}{HM \cdot HA} + \frac{1}{HN \cdot HB} + \frac{1}{HP \cdot HC} \ge \left(\frac{\sqrt{3}}{\sqrt{3} + 1}\right)^2 \cdot \frac{1}{r^2}.$$

Ta có $$\dfrac{1}{MB \cdot MC} = \dfrac{1}{OM^2} = \dfrac{1}{OB^2} + \dfrac{1}{OC^2} = \dfrac{1}{b^2} + \dfrac{1}{c^2}$$. Tương tự $$\dfrac{1}{PA \cdot PB} = \dfrac{1}{a^2} + \dfrac{1}{b^2}$$; $$\dfrac{1}{NC \cdot NA} = \dfrac{1}{c^2} + \dfrac{1}{a^2}$$.

Do đó:

$$\frac{1}{MB \cdot MC} + \frac{1}{NC \cdot NA} + \frac{1}{PA \cdot PB} = 2\left(\frac{1}{OA^2} + \frac{1}{OB^2} + \frac{1}{OC^2}\right) = \frac{2}{OH^2} = \frac{2}{h^2}.$$

Ta có bài toán sau:

**Bài toán 15.**

a) $$\dfrac{1}{MB \cdot MC} + \dfrac{1}{NC \cdot NA} + \dfrac{1}{PA \cdot PB} \ge \dfrac{2}{3}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)^2$$.

b) $$\dfrac{1}{MB \cdot MC} + \dfrac{1}{NC \cdot NA} + \dfrac{1}{PA \cdot PB} \ge \dfrac{1}{S_1} + \dfrac{1}{S_2} + \dfrac{1}{S_3}$$.

c) $$\dfrac{1}{MB \cdot MC} + \dfrac{1}{NC \cdot NA} + \dfrac{1}{PA \cdot PB} \ge \left(\dfrac{\sqrt{2}}{\sqrt{3} + 1}\right)^2 \cdot \dfrac{1}{r^2}$$.

Nếu gọi $$\alpha, \beta, \gamma$$ lần lượt là góc giữa các mặt bên $$(OBC), (OCA), (OAB)$$ với mặt phẳng đáy thì lúc đó ta có:

$$\sin^2\alpha = \frac{OH^2}{OM^2} = OH^2\left(\frac{1}{b^2} + \frac{1}{c^2}\right); \quad \sin^2\beta = OH^2\left(\frac{1}{c^2} + \frac{1}{a^2}\right); \quad \sin^2\gamma = OH^2\left(\frac{1}{a^2} + \frac{1}{b^2}\right).$$

Từ đó suy ra $$\sin^2\alpha + \sin^2\beta + \sin^2\gamma = 2 \Leftrightarrow \cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$$.

Áp dụng Bunyakovsky ta có $$\cos\alpha + \cos\beta + \cos\gamma \le \sqrt{3}$$.

Mặt khác ta có $$\cos\alpha = \dfrac{S_{\triangle HBC}}{S_{\triangle OBC}} = \dfrac{2S_{\triangle HBC}}{bc}$$, tương tự $$\cos\beta = \dfrac{2S_{\triangle HCA}}{ca}$$, $$\cos\gamma = \dfrac{2S_{\triangle HAB}}{ab}$$.

Do đó:

$$\frac{2S_{\triangle HBC}}{bc} + \frac{2S_{\triangle HCA}}{ca} + \frac{2S_{\triangle HAB}}{ab} \le \sqrt{3} \Leftrightarrow aS_{\triangle HBC} + bS_{\triangle HCA} + cS_{\triangle HAB} \le \frac{\sqrt{3}}{2} abc.$$

Ta có bài toán sau:

**Bài toán 16 (TH&TT, T3.2013).** $$aS_{\triangle HBC} + bS_{\triangle HCA} + cS_{\triangle HAB} \le \dfrac{\sqrt{3}}{2} abc$$.

Nếu gọi $$D, E, F$$ lần lượt là hình chiếu của $$H$$ lên các mặt phẳng $$(OBC), (OCA), (OAB)$$ lúc đó ta có:

$$HD = \frac{6V_{HOBC}}{bc}, \quad HE = \frac{6V_{HOCA}}{ca}, \quad HF = \frac{6V_{HOAB}}{ab}.$$

Từ đó suy ra $$V_{HOAB} + V_{HOBC} + V_{HOCA} = V$$. Xét tích sau:

$$HD \cdot HE \cdot HF = \frac{6^3 V_{HOAB} \cdot V_{HOBC} \cdot V_{HOCA}}{6^2 V^2} \le \frac{2}{9} \cdot \frac{(V_{HOAB} + V_{HOBC} + V_{HOCA})^3}{V^2} = \frac{2}{9} V.$$

Ta có:

**Bài toán 17.** $$HD \cdot HE \cdot HF \le \dfrac{2}{9} V$$.

Ta có $$\triangle OFH \sim \triangle HFP$$, từ đó ta có $$\dfrac{OF}{HF} = \dfrac{HF}{PF} \Leftrightarrow FO \cdot FP = HF^2$$;

$$\frac{1}{FO \cdot FP} = \frac{1}{FH^2} = \frac{1}{OH^2} + \frac{1}{HP^2} = \frac{1}{OH^2} + \frac{\tan^2\gamma}{OH^2} = \frac{1}{\cos^2\gamma \cdot OH^2}.$$

Tương tự $$\dfrac{1}{DO \cdot DM} = \dfrac{1}{\cos^2\alpha \cdot OH^2}$$; $$\dfrac{1}{EO \cdot EN} = \dfrac{1}{\cos^2\beta \cdot OH^2}$$. Do đó:

$$\frac{1}{DO \cdot DM} + \frac{1}{EO \cdot EN} + \frac{1}{FO \cdot FP} = \frac{1}{OH^2}\left(\frac{1}{\cos^2\alpha} + \frac{1}{\cos^2\beta} + \frac{1}{\cos^2\gamma}\right) \ge \frac{9}{\cos^2\alpha + \cos^2\beta + \cos^2\gamma} \cdot \frac{1}{OH^2} = \frac{9}{OH^2}.$$

Hoàn toàn tương tự như các bài toán 14 và 15 ta có bài toán sau:

**Bài toán 18.**

a) $$\dfrac{1}{DO \cdot DM} + \dfrac{1}{EO \cdot EN} + \dfrac{1}{FO \cdot FP} \ge 3\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)^2$$;

b) $$\dfrac{1}{DO \cdot DM} + \dfrac{1}{EO \cdot EN} + \dfrac{1}{FO \cdot FP} \ge \dfrac{9}{2}\left(\dfrac{1}{S_1} + \dfrac{1}{S_2} + \dfrac{1}{S_3}\right)$$;

c) $$\dfrac{1}{DO \cdot DM} + \dfrac{1}{EO \cdot EN} + \dfrac{1}{FO \cdot FP} \ge \left(\dfrac{3}{\sqrt{3} + 1}\right)^2 \cdot \dfrac{1}{r^2}$$.

**Bài toán 19.**

a) $$\dfrac{1}{HD^2} + \dfrac{1}{HE^2} + \dfrac{1}{HF^2} \ge 3\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)^2$$.

b) $$\dfrac{1}{HD^2} + \dfrac{1}{HE^2} + \dfrac{1}{HF^2} \ge \dfrac{9}{2}\left(\dfrac{1}{S_1} + \dfrac{1}{S_2} + \dfrac{1}{S_3}\right)$$.

c) $$\dfrac{1}{HD^2} + \dfrac{1}{HE^2} + \dfrac{1}{HF^2} \ge \left(\dfrac{3}{\sqrt{3} + 1}\right)^2 \cdot \dfrac{1}{r^2}$$.

Ta có $$HD = \dfrac{6V_{HOBC}}{bc} \Leftrightarrow \dfrac{1}{HD} = \dfrac{bc}{6V_{HOBC}}$$. Tương tự $$\dfrac{1}{HE} = \dfrac{ca}{6V_{HOCA}}$$, $$\dfrac{1}{HF} = \dfrac{ab}{6V_{HOAB}}$$. Suy ra:

$$\frac{1}{HD} + \frac{1}{HE} + \frac{1}{HF} = \frac{ab}{6V_{HOAB}} + \frac{bc}{6V_{HOBC}} + \frac{ca}{6V_{HOCA}} \quad (*).$$

Áp dụng BĐT Cauchy cho vế phải của $$(*)$$ ta có:

$$\frac{1}{HD} + \frac{1}{HE} + \frac{1}{HF} \ge \frac{1}{2}\sqrt[3]{\frac{a^2 b^2 c^2}{V_{HOAB} \cdot V_{HOBC} \cdot V_{HOCA}}} \ge \frac{3}{2}\sqrt[3]{\frac{6^2 V^2}{V^3}} = \frac{3\sqrt[3]{36}}{2\sqrt[3]{V}}.$$

Ta có bài toán:

**Bài toán 20.** $$\dfrac{1}{HD} + \dfrac{1}{HE} + \dfrac{1}{HF} \ge \dfrac{3\sqrt[3]{36}}{2\sqrt[3]{V}}$$.

Áp dụng BĐT Schwarzt cho vế phải của $$(*)$$ ta có:

$$\frac{1}{HD} + \frac{1}{HE} + \frac{1}{HF} \ge \frac{(\sqrt{ab} + \sqrt{bc} + \sqrt{ca})^2}{6(V_{HOAB} + V_{HOBC} + V_{HOCA})} \ge \frac{3\sqrt{abc}(\sqrt{a} + \sqrt{b} + \sqrt{c})}{abc} = 3\left(\frac{1}{\sqrt{ab}} + \frac{1}{\sqrt{bc}} + \frac{1}{\sqrt{ca}}\right).$$

Ta có bài toán sau là kết quả làm chặt bài toán 20 trên:

**Bài toán 21.** $$\dfrac{1}{HD} + \dfrac{1}{HE} + \dfrac{1}{HF} \ge 3\left(\dfrac{1}{\sqrt{ab}} + \dfrac{1}{\sqrt{bc}} + \dfrac{1}{\sqrt{ca}}\right)$$.

Gọi $$R$$ là bán kính đường tròn ngoại tiếp $$\triangle ABC$$, ta có:

$$R = \frac{\sqrt{a^2 + b^2}}{2\sin C} = \frac{\sqrt{b^2 + c^2}}{2\sin A} = \frac{\sqrt{c^2 + a^2}}{2\sin B} = \frac{\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}}{2\sin A + 2\sin B + 2\sin C}$$

$$\ge \frac{a + b + c}{\sqrt{2}(\sin A + \sin B + \sin C)} \ge \frac{\sqrt{6}(a + b + c)}{9}.$$

Ta có bài toán:

**Bài toán 22.** $$R \ge \dfrac{\sqrt{6}(a + b + c)}{9}$$.

Áp dụng bài toán 7: $$a + b + c \ge 3\sqrt{3}(\sqrt{3} + 1)r$$, ta có bài toán:

**Bài toán 23.** $$R \ge (\sqrt{2} + \sqrt{6})r$$.

Lại có:

$$R = \frac{\sqrt{(a^2 + b^2)(b^2 + c^2)(c^2 + a^2)}}{4S_4} = \frac{h\sqrt{(a^2 + b^2)(b^2 + c^2)(c^2 + a^2)}}{12V} = \frac{h\sqrt{(a^2 + b^2)(b^2 + c^2)(c^2 + a^2)}}{2abc} \ge \sqrt{2}h \Leftrightarrow h \le \frac{\sqrt{2}}{2} R.$$

Ta có bài toán:

**Bài toán 24 (TH&TT, T3.2011).** $$h \le \dfrac{\sqrt{2}}{2} R$$.

Gọi $$R_1$$ là bán kính mặt cầu ngoại tiếp tứ diện $$OABC$$ lúc đó ta dễ thấy:

$$R_1 = \frac{1}{2}\sqrt{a^2 + b^2 + c^2}; \qquad S_4 = \frac{3V}{h} = \frac{1}{2}abc\sqrt{\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}} = \frac{1}{2}\sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2};$$

$$r = \frac{3V}{S_1 + S_2 + S_3 + S_4} = \frac{\dfrac{1}{2}abc}{\dfrac{1}{2}(ab + bc + ca) + \dfrac{1}{2}\sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2}} = \frac{abc}{ab + bc + ca + \sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2}}.$$

Áp dụng các BĐT:

$$\frac{ab + bc + ca}{\sqrt{3}} \le \sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2} \quad \text{và} \quad abc = \left(\sqrt[3]{a^2 b^2 c^2}\right)^{\frac{3}{2}} \le \left(\sqrt{\frac{ab + bc + ca}{3}}\right)^3 \le \frac{(ab + bc + ca)\sqrt{a^2 + b^2 + c^2}}{3\sqrt{3}},$$

ta có:

$$r \le \frac{\dfrac{(ab + bc + ca)\sqrt{a^2 + b^2 + c^2}}{3\sqrt{3}}}{ab + bc + ca + \dfrac{ab + bc + ca}{\sqrt{3}}} = \frac{1}{3(\sqrt{3} + 1)}\sqrt{a^2 + b^2 + c^2} \Leftrightarrow R_1 \ge \frac{3(\sqrt{3} + 1)}{2} r.$$

Ta có bài toán:

**Bài toán 25.** $$R_1 \ge \dfrac{3(\sqrt{3} + 1)}{2} r$$.

Áp dụng bài toán 4: $$r \ge \dfrac{1}{\sqrt{3} + 1} h$$, ta có $$R_1 \ge \dfrac{3}{2} h$$. Ta có bài toán sau:

**Bài toán 26.** $$R_1 \ge \dfrac{3}{2} h$$.

## Bài tập

Cho tứ diện $$OABC$$ có $$OA, OB, OC$$ đôi một vuông góc, đường cao $$OH$$. Đặt $$OA = a$$, $$OB = b$$, $$OC = c$$, $$OH = h$$. Gọi $$r$$ là bán kính mặt cầu nội tiếp tứ diện $$OABC$$.

1) Chứng minh: $$\dfrac{1}{r} = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{h}$$.

2) Hãy xây dựng các bài toán bất đẳng thức hình học từ đẳng thức trên.
